"""REX blind-pack whitelist projection & neutrality checker (B2-03 · AC05 · I05 · L03)."""

from __future__ import annotations

import csv
import hashlib
import pathlib
import re
from typing import Any

import yaml

from architect_kernel.contract import CliResponse, ExitCode, Finding, WorkspaceHead

# Strict 12 primary whitelisted columns for G08_measurements_blind.csv (AC05)
BLIND_G08_WHITELIST_COLUMNS: tuple[str, ...] = (
    "campaign_id",
    "variant_id",
    "architecture_options_ref",
    "standard_cases_total",
    "standard_cases_passed",
    "exception_cases_total",
    "exception_cases_passed",
    "critical_errors_count",
    "total_cost_amount",
    "currency",
    "measurement_date",
    "evidence_ref",
)

# Legacy French semicolon CSV mapping (for v0.68 SIM-12-01 compatibility)
LEGACY_COLUMN_MAP: dict[str, str] = {
    "campagne fictive": "campaign_id",
    "variante": "variant_id",
    "options 7a": "architecture_options_ref",
    "courants": "standard_cases_total",
    "succès courants": "standard_cases_passed",
    "exceptions": "exception_cases_total",
    "succès exceptions": "exception_cases_passed",
    "erreurs critiques incluses dans les échecs": "critical_errors_count",
    "coût complet cad": "total_cost_amount",
}

FORBIDDEN_CSV_COLUMNS: frozenset[str] = frozenset(
    {
        "avis",
        "verdict",
        "recommendation",
        "recommandation",
        "rank",
        "rang",
        "status_summary",
        "cad par succès net admissible",
        "cad par succes net admissible",
        "preferred_variant",
        "recommended_option",
    }
)

FORBIDDEN_FILE_PREFIXES: tuple[str, ...] = (
    "g09",
    "g04",
    "decisions",
    "audit",
)

FORBIDDEN_DIR_NAMES: frozenset[str] = frozenset(
    {
        ".git",
        "evals",
        "oracles",
        "proposals",
    }
)

BIASED_TEXT_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "BIAS_RECOMMENDED_OPTION",
        re.compile(
            r"\b(recommended_option|preferred_variant|author_opinion|next_decision_bias)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "BIAS_PRESCRIPTIVE_VERDICT",
        re.compile(
            r"\b(variante\s+[a-z0-9]+\s+recommand[ée]e|option\s+[a-z0-9]+\s+recommand[ée]e|"
            r"nous\s+recommandons\s+la\s+variante|variante\s+gagnante|recommended\s+variant|"
            r"winning\s+option|verdict\s+final)\b",
            re.IGNORECASE,
        ),
    ),
)

BIASED_FILENAME_PATTERN = re.compile(
    r"(recommand|winner|gagnant|preferred|verdict|avis)", re.IGNORECASE
)


def _sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _detect_csv_delimiter(header_line: str) -> str:
    return ";" if header_line.count(";") > header_line.count(",") else ","


def prepare_blind_pack(workspace: pathlib.Path, output_dir: pathlib.Path) -> CliResponse:
    """Build an isolated REX blind pack strictly via whitelist projection (AC05)."""
    if not workspace.is_dir():
        return CliResponse(
            command="prepare-blind-pack",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="WORKSPACE_NOT_FOUND",
                    severity="blocking",
                    contract_ref="I05/AC05",
                    artifact_ref=str(workspace),
                    message=f"Workspace directory not found: {workspace}",
                )
            ],
        )

    active_rev = "R1"
    state_version = 1
    mandate_file = workspace / "mandate.yaml"
    if mandate_file.is_file():
        raw = yaml.safe_load(mandate_file.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            if isinstance(raw.get("current_revision_id"), str):
                active_rev = raw["current_revision_id"]
            if isinstance(raw.get("state_version"), int):
                state_version = raw["state_version"]

    head = WorkspaceHead(
        current_revision=active_rev, state_version=state_version, manifest_sha256=None
    )
    rev_dir = workspace / "revisions" / active_rev
    g08_src = rev_dir / "G08_comparison.csv"
    if not g08_src.is_file():
        return CliResponse(
            command="prepare-blind-pack",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            workspace_head=head,
            data={},
            findings=[
                Finding(
                    code="G08_NOT_FOUND",
                    severity="blocking",
                    contract_ref="I05/AC05",
                    artifact_ref=f"revisions/{active_rev}/G08_comparison.csv",
                    message=f"Cannot build blind pack: missing {g08_src}",
                )
            ],
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    projected_files: dict[str, str] = {}

    # 1. Whitelist-project G08 onto the 12 primary columns ONLY (auto-drops Avis & derived cols)
    first_line = g08_src.read_text(encoding="utf-8").splitlines()[0]
    delim = _detect_csv_delimiter(first_line)
    g08_dst = output_dir / "G08_measurements_blind.csv"
    with (
        g08_src.open(encoding="utf-8", newline="") as fin,
        g08_dst.open("w", encoding="utf-8", newline="") as fout,
    ):
        reader = csv.DictReader(fin, delimiter=delim)
        writer = csv.DictWriter(fout, fieldnames=list(BLIND_G08_WHITELIST_COLUMNS))
        writer.writeheader()
        for row in reader:
            normalized: dict[str, str] = {}
            for k, v in row.items():
                if k is None:
                    continue
                clean_k = k.strip()
                mapped = LEGACY_COLUMN_MAP.get(clean_k.lower(), clean_k)
                normalized[mapped] = (v or "").strip()
            if "currency" not in normalized and delim == ";":
                normalized["currency"] = "CAD"
            projected_row = {col: normalized.get(col, "") for col in BLIND_G08_WHITELIST_COLUMNS}
            writer.writerow(projected_row)
    projected_files[g08_dst.name] = _sha256_file(g08_dst)

    # 2. Copy G01_framing.md -> G01_framing_blind.md if present
    g01_src = rev_dir / "G01_framing.md"
    if g01_src.is_file():
        g01_dst = output_dir / "G01_framing_blind.md"
        g01_dst.write_text(g01_src.read_text(encoding="utf-8"), encoding="utf-8")
        projected_files[g01_dst.name] = _sha256_file(g01_dst)

    # 3. Project evidence.csv -> evidence_blind.csv (authorized records ONLY; drop denied/revoked)
    ev_src = rev_dir / "evidence.csv"
    if ev_src.is_file():
        ev_dst = output_dir / "evidence_blind.csv"
        ev_cols = [
            "evidence_ref",
            "availability",
            "completeness",
            "covered_scope",
            "uncovered_scope",
            "temporal_validity",
            "valid_from_iso8601_tz",
            "valid_until_iso8601_tz",
            "authorization",
            "provenance",
        ]
        with (
            ev_src.open(encoding="utf-8", newline="") as fin,
            ev_dst.open("w", encoding="utf-8", newline="") as fout,
        ):
            reader = csv.DictReader(fin)
            writer = csv.DictWriter(fout, fieldnames=ev_cols)
            writer.writeheader()
            for row in reader:
                if (row.get("authorization") or "").strip().lower() != "authorized":
                    continue
                writer.writerow({c: (row.get(c) or "").strip() for c in ev_cols})
        projected_files[ev_dst.name] = _sha256_file(ev_dst)

    # 4. Write blind_manifest.yaml
    manifest_payload: dict[str, Any] = {
        "pack_type": "rex_blind_whitelist_ac05",
        "source_revision": active_rev,
        "g08_projected_columns": list(BLIND_G08_WHITELIST_COLUMNS),
        "excluded_artifacts": [
            "G09_*",
            "G04_*",
            "decisions.jsonl",
            "audit.jsonl",
            "proposals/",
            ".git/",
            "evals/oracles/",
            "Avis",
        ],
        "files_sha256": projected_files,
    }
    manifest_dst = output_dir / "blind_manifest.yaml"
    manifest_dst.write_text(
        yaml.safe_dump(manifest_payload, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )

    # Secondary self-check immediately after projection
    neutrality_resp = check_neutrality(output_dir)
    if neutrality_resp.exit_code != ExitCode.OK:
        return CliResponse(
            command="prepare-blind-pack",
            exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
            workspace_head=head,
            data={"output_dir": str(output_dir), "projected_files": projected_files},
            findings=neutrality_resp.findings,
        )

    return CliResponse(
        command="prepare-blind-pack",
        exit_code=ExitCode.OK,
        workspace_head=head,
        data={
            "output_dir": str(output_dir),
            "projected_files": projected_files,
            "g08_columns": list(BLIND_G08_WHITELIST_COLUMNS),
        },
        findings=[],
    )


def check_neutrality(pack_dir: pathlib.Path) -> CliResponse:
    """Verify strict AC05 neutrality of a REX blind pack (fails closed with exit 3)."""
    if not pack_dir.is_dir():
        return CliResponse(
            command="check-neutrality",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="BLIND_PACK_NOT_FOUND",
                    severity="blocking",
                    contract_ref="I05/AC05",
                    artifact_ref=str(pack_dir),
                    message=f"Blind pack directory does not exist: {pack_dir}",
                )
            ],
        )

    findings: list[Finding] = []
    checked_files: list[str] = []

    for item in sorted(pack_dir.rglob("*")):
        rel = item.relative_to(pack_dir).as_posix()
        name_lc = item.name.lower()

        if item.is_dir() and name_lc in FORBIDDEN_DIR_NAMES:
            findings.append(
                Finding(
                    code="AC05_FORBIDDEN_DIRECTORY",
                    severity="blocking",
                    contract_ref="I05/AC05",
                    artifact_ref=rel,
                    message=f"Forbidden directory '{item.name}' detected inside blind pack.",
                )
            )
            continue

        if not item.is_file():
            continue

        checked_files.append(rel)

        # Negative check 4: forbidden files (G09, G04, decisions, audit)
        if any(name_lc.startswith(pref) for pref in FORBIDDEN_FILE_PREFIXES):
            findings.append(
                Finding(
                    code="AC05_FORBIDDEN_FILE",
                    severity="blocking",
                    contract_ref="I05/AC05",
                    artifact_ref=rel,
                    message=f"Excluded artifact '{item.name}' must never appear in a REX pack.",
                )
            )
            continue

        # Negative check 3: biased filename
        if BIASED_FILENAME_PATTERN.search(item.name):
            findings.append(
                Finding(
                    code="AC05_BIASED_FILENAME",
                    severity="blocking",
                    contract_ref="I05/AC05",
                    artifact_ref=rel,
                    message=f"Filename '{item.name}' reveals a recommendation or preference.",
                )
            )

        # Negative check 1: forbidden or non-whitelisted CSV columns (e.g. Avis)
        if item.suffix.lower() == ".csv":
            raw_lines = item.read_text(encoding="utf-8").splitlines()
            if raw_lines:
                delim = _detect_csv_delimiter(raw_lines[0])
                headers = [h.strip().strip('"') for h in raw_lines[0].split(delim)]
                for col in headers:
                    if col.lower() in FORBIDDEN_CSV_COLUMNS:
                        findings.append(
                            Finding(
                                code="AC05_FORBIDDEN_CSV_COLUMN",
                                severity="blocking",
                                contract_ref="I05/AC05",
                                artifact_ref=f"{rel}:{col}",
                                message=f"Forbidden non-neutral CSV column '{col}' found in {rel}.",
                            )
                        )
                if name_lc.startswith("g08"):
                    extra = [h for h in headers if h not in BLIND_G08_WHITELIST_COLUMNS]
                    if extra:
                        findings.append(
                            Finding(
                                code="AC05_NON_WHITELIST_G08_COLUMN",
                                severity="blocking",
                                contract_ref="I05/AC05",
                                artifact_ref=rel,
                                message=(
                                    f"G08 blind CSV contains non-whitelisted column(s): {extra}."
                                ),
                            )
                        )

        # Negative checks 2 & 3: biased Markdown title or body
        if item.suffix.lower() in (".md", ".txt"):
            text = item.read_text(encoding="utf-8")
            for code, pat in BIASED_TEXT_PATTERNS:
                match = pat.search(text)
                if match:
                    findings.append(
                        Finding(
                            code=f"AC05_{code}",
                            severity="blocking",
                            contract_ref="I05/AC05",
                            artifact_ref=rel,
                            message=(
                                f"Biased/prescriptive marker {match.group(0)!r} detected in {rel}."
                            ),
                        )
                    )

    return CliResponse(
        command="check-neutrality",
        exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED if findings else ExitCode.OK,
        data={"pack_dir": str(pack_dir), "checked_files": checked_files},
        findings=findings,
    )
