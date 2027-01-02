"""CLI Contract v1.0 entrypoint for architect-kernel (ADR-007 · B1-03)."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
from collections.abc import Sequence
from typing import Any, NoReturn

import yaml

from architect_kernel import CONTRACT_VERSION
from architect_kernel.contract import (
    CliResponse,
    ExitCode,
    Finding,
    WorkspaceHead,
    parse_strict_iso8601_tz,
)
from architect_kernel.rules.access import check_access
from architect_kernel.rules.decisions import validate_decisions_file
from architect_kernel.rules.evaluator import evaluate_workspace
from architect_kernel.rules.neutrality import check_neutrality, prepare_blind_pack
from architect_kernel.schemas import load_evidence_csv_as_records, validate_against_schema


class ContractArgumentError(Exception):
    """Raised when CLI invocation violates CLI Contract v1.0 syntax."""


class _ContractArgumentParser(argparse.ArgumentParser):
    """ArgumentParser that raises instead of calling sys.exit directly."""

    def error(self, message: str) -> NoReturn:
        raise ContractArgumentError(message)


def _sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _build_parser() -> _ContractArgumentParser:
    parser = _ContractArgumentParser(
        prog="architect-kernel",
        description="Minimal deterministic local validation kernel (CLI Contract v1.0, ADR-007).",
    )
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="json",
        help="Output format on stdout (default: json).",
    )
    parser.add_argument(
        "--contract-version",
        default="1",
        help="Requested CLI Contract major version (supported: 1 or 1.0).",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_validate = sub.add_parser(
        "validate", help="Validate mandate workspace schemas and integrity."
    )
    p_validate.add_argument("--workspace", required=True, type=pathlib.Path)
    p_validate.add_argument("--profile", required=False, type=pathlib.Path)

    p_eval = sub.add_parser("evaluate", help="Deterministic G08 Decimal evaluation (AC13, MC-01).")
    p_eval.add_argument("--workspace", required=True, type=pathlib.Path)
    p_eval.add_argument("--revision", required=False, default=None)
    p_eval.add_argument("--as-of", required=False, default=None)

    p_access = sub.add_parser(
        "check-access", help="5D evidence access/expiry checks (AC03/AC04/AC08/AC20/AC17-core)."
    )
    p_access.add_argument("--workspace", required=True, type=pathlib.Path)
    p_access.add_argument("--profile", required=True, type=pathlib.Path)
    p_access.add_argument("--actor", required=True)
    p_access.add_argument("--usage", required=True)
    p_access.add_argument("--destination", required=True)
    p_access.add_argument("--as-of", required=True)

    p_blind = sub.add_parser(
        "prepare-blind-pack", help="Whitelist REX blind pack projection (AC05)."
    )
    p_blind.add_argument("--workspace", required=True, type=pathlib.Path)
    p_blind.add_argument("--output", required=True, type=pathlib.Path)

    p_neut = sub.add_parser("check-neutrality", help="REX neutrality verification (AC05).")
    p_neut.add_argument("--pack", required=True, type=pathlib.Path)

    p_prop = sub.add_parser(
        "propose-revision", help="Transactional HEAD.json publication (implemented in B3-01)."
    )
    p_prop.add_argument("--workspace", required=True, type=pathlib.Path)
    p_prop.add_argument("--parent", required=True)
    p_prop.add_argument("--expected-state-version", required=True, type=int)
    p_prop.add_argument("--input", required=True, type=pathlib.Path)

    p_hand = sub.add_parser("handover", help="Formal H01 handover checks (implemented in B3-01).")
    p_hand.add_argument("--workspace", required=True, type=pathlib.Path)
    p_hand.add_argument("--profile", required=True, type=pathlib.Path)
    hand_mode = p_hand.add_mutually_exclusive_group()
    hand_mode.add_argument("--verify", action="store_true")
    hand_mode.add_argument("--generate", action="store_true")

    p_rec = sub.add_parser(
        "recover", help="Incomplete staging/crash recovery (implemented in B3-01)."
    )
    p_rec.add_argument("--workspace", required=True, type=pathlib.Path)
    rec_mode = p_rec.add_mutually_exclusive_group()
    rec_mode.add_argument("--inspect", action="store_true")
    rec_mode.add_argument("--quarantine", action="store_true")

    return parser


def _handle_validate(workspace: pathlib.Path, profile_path: pathlib.Path | None) -> CliResponse:
    findings: list[Finding] = []
    checked_artifacts: list[str] = []
    workspace_head: WorkspaceHead | None = None

    if not workspace.is_dir():
        findings.append(
            Finding(
                code="WORKSPACE_NOT_FOUND",
                severity="blocking",
                contract_ref="ADR-002/B1-03",
                artifact_ref=str(workspace),
                message=f"Mandate workspace directory does not exist: {workspace}",
            )
        )
        return CliResponse(
            command="validate",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={"checked_artifacts": checked_artifacts},
            findings=findings,
        )

    # 1. Validate mandate.yaml (mandatory)
    mandate_file = workspace / "mandate.yaml"
    mandate_data: dict[str, Any] | None = None
    if not mandate_file.is_file():
        findings.append(
            Finding(
                code="MISSING_MANDATE_YAML",
                severity="blocking",
                contract_ref="ADR-002/B1-02",
                artifact_ref="mandate.yaml",
                message="Mandatory mandate.yaml file is missing in workspace.",
            )
        )
    else:
        try:
            loaded = yaml.safe_load(mandate_file.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            findings.append(
                Finding(
                    code="YAML_SYNTAX_ERROR",
                    severity="blocking",
                    contract_ref="ADR-007/B1-02",
                    artifact_ref="mandate.yaml",
                    message=f"Invalid YAML syntax in mandate.yaml: {exc}",
                )
            )
        else:
            checked_artifacts.append("mandate.yaml")
            schema_findings = validate_against_schema(loaded, "mandate", "mandate.yaml")
            findings.extend(schema_findings)
            if not schema_findings and isinstance(loaded, dict):
                mandate_data = loaded

    # 2. Validate optional HEAD.json and sealed revision_manifest.json integrity
    head_file = workspace / "HEAD.json"
    integrity_failure = False
    active_revision: str | None = (
        str(mandate_data["current_revision_id"]) if mandate_data is not None else None
    )
    if head_file.is_file():
        try:
            head_raw = json.loads(head_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            findings.append(
                Finding(
                    code="JSON_SYNTAX_ERROR",
                    severity="blocking",
                    contract_ref="ADR-002/HEAD",
                    artifact_ref="HEAD.json",
                    message=f"Invalid JSON syntax in HEAD.json: {exc}",
                )
            )
        else:
            checked_artifacts.append("HEAD.json")
            head_findings = validate_against_schema(head_raw, "head", "HEAD.json")
            findings.extend(head_findings)
            if not head_findings and isinstance(head_raw, dict):
                active_revision = str(head_raw["current_revision"])
                workspace_head = WorkspaceHead(
                    current_revision=active_revision,
                    state_version=int(head_raw["state_version"]),
                    manifest_sha256=str(head_raw["manifest_sha256"]),
                )
                manifest_file = workspace / "revisions" / active_revision / "revision_manifest.json"
                if not manifest_file.is_file():
                    integrity_failure = True
                    findings.append(
                        Finding(
                            code="REVISION_MANIFEST_MISSING",
                            severity="fatal",
                            contract_ref="ADR-002/AC01",
                            artifact_ref=f"revisions/{active_revision}/revision_manifest.json",
                            message=(
                                "HEAD.json points to a revision without revision_manifest.json."
                            ),
                        )
                    )
                else:
                    actual_hash = _sha256_file(manifest_file)
                    if actual_hash != head_raw["manifest_sha256"]:
                        integrity_failure = True
                        findings.append(
                            Finding(
                                code="REVISION_TAMPER_DETECTED",
                                severity="fatal",
                                contract_ref="ADR-002/AC01",
                                artifact_ref=f"revisions/{active_revision}/revision_manifest.json",
                                message=(
                                    f"HEAD.manifest_sha256 mismatch: expected "
                                    f"{head_raw['manifest_sha256']}, got {actual_hash}."
                                ),
                            )
                        )
    elif mandate_data is not None and active_revision is not None:
        workspace_head = WorkspaceHead(
            current_revision=active_revision,
            state_version=int(mandate_data["state_version"]),
            manifest_sha256=None,
        )

    # 3. Validate evidence.csv 5D records in active revision if present
    if active_revision is not None:
        evidence_csv = workspace / "revisions" / active_revision / "evidence.csv"
        if evidence_csv.is_file():
            checked_artifacts.append(f"revisions/{active_revision}/evidence.csv")
            records = load_evidence_csv_as_records(evidence_csv)
            for idx, record in enumerate(records, start=2):
                ref = record.get("evidence_ref") or f"row-{idx}"
                findings.extend(
                    validate_against_schema(
                        record,
                        "evidence",
                        f"revisions/{active_revision}/evidence.csv:{ref}",
                    )
                )

    # 4. Validate optional decisions.jsonl (TR24 / AC09 -> exit 3 on ambiguous approval)
    decisions_file = workspace / "decisions.jsonl"
    decision_policy_blocked = False
    if decisions_file.is_file():
        checked_artifacts.append("decisions.jsonl")
        dec_code, dec_findings = validate_decisions_file(decisions_file)
        findings.extend(dec_findings)
        if dec_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED:
            decision_policy_blocked = True

    # 5. Validate optional profile.yaml
    if profile_path is not None:
        if not profile_path.is_file():
            findings.append(
                Finding(
                    code="PROFILE_NOT_FOUND",
                    severity="blocking",
                    contract_ref="R06/B1-02",
                    artifact_ref=str(profile_path),
                    message=f"Profile file not found: {profile_path}",
                )
            )
        else:
            try:
                prof_raw = yaml.safe_load(profile_path.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                findings.append(
                    Finding(
                        code="YAML_SYNTAX_ERROR",
                        severity="blocking",
                        contract_ref="R06/B1-02",
                        artifact_ref=str(profile_path),
                        message=f"Invalid YAML syntax in profile: {exc}",
                    )
                )
            else:
                checked_artifacts.append(str(profile_path))
                findings.extend(validate_against_schema(prof_raw, "profile", str(profile_path)))

    if integrity_failure:
        exit_code = ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    elif decision_policy_blocked:
        exit_code = ExitCode.POLICY_OR_INVARIANT_BLOCKED
    elif findings:
        exit_code = ExitCode.USAGE_OR_SCHEMA_ERROR
    else:
        exit_code = ExitCode.OK

    return CliResponse(
        command="validate",
        exit_code=exit_code,
        workspace_head=workspace_head,
        data={"checked_artifacts": checked_artifacts, "findings_count": len(findings)},
        findings=findings,
    )


def _handle_deferred_subcommand(command: str, as_of: str | None = None) -> CliResponse:
    if as_of is not None:
        try:
            parse_strict_iso8601_tz(as_of)
        except ValueError as exc:
            return CliResponse(
                command=command,
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                data={"implemented": False},
                findings=[
                    Finding(
                        code="INVALID_ISO8601_TIMESTAMP",
                        severity="blocking",
                        contract_ref="ADR-007/AC20",
                        artifact_ref="--as-of",
                        message=str(exc),
                    )
                ],
            )
    return CliResponse(
        command=command,
        exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
        data={"implemented": False, "scheduled_epic": "MVP-0B B3"},
        findings=[
            Finding(
                code="SUBCOMMAND_DEFERRED_TO_B3",
                severity="blocking",
                contract_ref="ADR-007/B3-01",
                artifact_ref=command,
                message=(
                    f"Subcommand '{command}' CLI Contract v1.0 interface is registered; "
                    "transactional workspace engine will be implemented in MVP-0B Epic B3."
                ),
            )
        ],
    )


def execute(argv: Sequence[str]) -> tuple[CliResponse, str, str]:
    """Execute CLI Contract v1.0 and return (response, fmt, stderr_msg)."""
    parser = _build_parser()
    fmt = "json"
    # Pre-scan --format so even argument errors honor --format text/json cleanly
    for idx, tok in enumerate(argv):
        if tok == "--format" and idx + 1 < len(argv) and argv[idx + 1] in ("json", "text"):
            fmt = argv[idx + 1]
        elif tok.startswith("--format="):
            candidate = tok.split("=", 1)[1]
            if candidate in ("json", "text"):
                fmt = candidate

    try:
        ns = parser.parse_args(list(argv))
    except ContractArgumentError as exc:
        resp = CliResponse(
            command="cli",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="CLI_USAGE_ERROR",
                    severity="blocking",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref="argv",
                    message=str(exc),
                )
            ],
        )
        return resp, fmt, f"CLI usage error: {exc}"

    fmt = str(ns.format)
    req_ver = str(ns.contract_version)
    if req_ver not in ("1", CONTRACT_VERSION):
        msg = (
            f"Unsupported --contract-version '{req_ver}' "
            f"(supported: '1' or '{CONTRACT_VERSION}')."
        )
        resp = CliResponse(
            command=str(ns.command),
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={"requested_contract_version": req_ver, "supported": ["1", CONTRACT_VERSION]},
            findings=[
                Finding(
                    code="UNSUPPORTED_CONTRACT_VERSION",
                    severity="blocking",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref="--contract-version",
                    message=msg,
                )
            ],
        )
        return resp, fmt, msg

    cmd = str(ns.command)
    if cmd == "validate":
        resp = _handle_validate(ns.workspace, ns.profile)
        stderr_msg = (
            f"validate completed with exit_code={int(resp.exit_code)} "
            f"({len(resp.findings)} finding(s))"
        )
        return resp, fmt, stderr_msg
    if cmd == "evaluate":
        resp = evaluate_workspace(ns.workspace, revision=ns.revision, as_of=ns.as_of)
        return resp, fmt, f"evaluate completed with exit_code={int(resp.exit_code)}"
    if cmd == "check-access":
        resp = check_access(
            ns.workspace,
            ns.profile,
            actor=str(ns.actor),
            usage=str(ns.usage),
            destination=str(ns.destination),
            as_of=str(ns.as_of),
        )
        return resp, fmt, f"check-access completed with exit_code={int(resp.exit_code)}"
    if cmd == "prepare-blind-pack":
        resp = prepare_blind_pack(ns.workspace, ns.output)
        return resp, fmt, f"prepare-blind-pack completed with exit_code={int(resp.exit_code)}"
    if cmd == "check-neutrality":
        resp = check_neutrality(ns.pack)
        return resp, fmt, f"check-neutrality completed with exit_code={int(resp.exit_code)}"

    as_of_val: str | None = getattr(ns, "as_of", None)
    resp = _handle_deferred_subcommand(cmd, as_of=as_of_val)
    return resp, fmt, resp.findings[0].message


def main(argv: Sequence[str] | None = None) -> int:
    """Process entrypoint for `architect-kernel`."""
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        response, fmt, stderr_msg = execute(args)
    except Exception as exc:  # pragma: no cover - defensive contract fallback
        response = CliResponse(
            command="cli",
            exit_code=ExitCode.INTERNAL_ERROR,
            data={},
            findings=[
                Finding(
                    code="INTERNAL_UNHANDLED_ERROR",
                    severity="fatal",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref="architect-kernel",
                    message=str(exc) or exc.__class__.__name__,
                )
            ],
        )
        fmt = "json"
        stderr_msg = f"Internal kernel error: {exc}"

    if fmt == "json":
        sys.stdout.write(response.render_json() + "\n")
    else:
        sys.stdout.write(response.render_text() + "\n")
    if stderr_msg:
        sys.stderr.write(stderr_msg + "\n")
    return int(response.exit_code)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
