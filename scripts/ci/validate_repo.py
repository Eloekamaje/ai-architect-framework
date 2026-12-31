#!/usr/bin/env python3
"""Static repository hygiene validator for Mission 002A (A1-01).

NOTE: This script performs static repository hygiene checks ONLY
(Markdown links, design references, YAML/JSON/CSV syntax, per-skill
Agent Skills validation when present, and preservation of the frozen
docs/design/conception/ baseline). It is NOT the MVP-0B deterministic
domain validation kernel (src/architect_kernel/).
"""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import shutil
import subprocess
import sys
from typing import Any

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
CONCEPTION_DIR = REPO_ROOT / "docs" / "design" / "conception"
SKILLS_DIR = REPO_ROOT / "framework" / "skills"

SCAN_MD_DIRS = [
    REPO_ROOT / "docs" / "architecture",
    REPO_ROOT / "framework",
    REPO_ROOT / "providers",
    REPO_ROOT / "profiles",
]
SCAN_MD_FILES = [
    REPO_ROOT / "README.md",
    REPO_ROOT / "AGENTS.md",
]

STRUCTURED_DIRS = [
    REPO_ROOT / "framework",
    REPO_ROOT / "providers",
    REPO_ROOT / "profiles",
]

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
CONCEPTION_REF_RE = re.compile(
    r"`((?:docs/design/conception/)?([0-9][0-9A-Za-z_]*/[A-Za-z0-9_./-]+\.(?:md|csv|txt|zip)))`"
)

REQUIRED_PATTERN_FIELDS = [
    "id",
    "name",
    "family",
    "description",
    "business_problem",
    "applicability",
    "contraindications",
    "prerequisites",
    "existing_enterprise_capabilities",
    "architecture_trade_offs",
    "security_considerations",
    "information_classification_constraints",
    "risks_and_mitigations",
    "operational_considerations",
    "cost_drivers",
    "evaluation_criteria",
    "alternatives",
    "reversibility",
    "references",
    "review_date",
]


def collect_markdown_files() -> list[pathlib.Path]:
    files: list[pathlib.Path] = [p for p in SCAN_MD_FILES if p.is_file()]
    for directory in SCAN_MD_DIRS:
        if directory.is_dir():
            files.extend(sorted(directory.rglob("*.md")))
    return sorted(set(files))


def validate_markdown_links_and_refs(errors: list[str]) -> tuple[int, int, int]:
    conception_files = (
        {
            str(p.relative_to(CONCEPTION_DIR))
            for p in CONCEPTION_DIR.rglob("*")
            if p.is_file()
        }
        if CONCEPTION_DIR.is_dir()
        else set()
    )
    md_files = collect_markdown_files()
    links_checked = 0
    refs_checked = 0

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        # Strip fenced code blocks so illustrative commands/examples are not misparsed.
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

        for match in LINK_RE.finditer(stripped):
            target = match.group(1).strip()
            if (
                target.startswith("http://")
                or target.startswith("https://")
                or target.startswith("mailto:")
                or target.startswith("#")
            ):
                continue
            links_checked += 1
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"[BROKEN_LINK] {md_file.relative_to(REPO_ROOT)} -> {target}"
                )

        for match in CONCEPTION_REF_RE.finditer(stripped):
            rel_ref = match.group(2)
            refs_checked += 1
            if rel_ref not in conception_files:
                errors.append(
                    f"[MISSING_DESIGN_REF] {md_file.relative_to(REPO_ROOT)} -> {rel_ref}"
                )

    return len(md_files), links_checked, refs_checked


def validate_structured_files(errors: list[str]) -> dict[str, int]:
    counts = {"json": 0, "yaml": 0, "csv": 0, "patterns": 0}
    seen_pattern_ids: set[str] = set()

    for base in STRUCTURED_DIRS:
        if not base.is_dir():
            continue

        for path in sorted(base.rglob("*.json")):
            counts["json"] += 1
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except Exception as exc:  # noqa: BLE001
                errors.append(f"[INVALID_JSON] {path.relative_to(REPO_ROOT)}: {exc}")

        for path in sorted(list(base.rglob("*.yaml")) + list(base.rglob("*.yml"))):
            counts["yaml"] += 1
            try:
                data: Any = yaml.safe_load(path.read_text(encoding="utf-8"))
                if data is None:
                    errors.append(f"[EMPTY_YAML] {path.relative_to(REPO_ROOT)}")
                    continue
                # Verify architecture pattern catalog completeness when validating pattern files.
                if (
                    "architecture-patterns" in path.parts
                    and path.name != "index.yaml"
                    and isinstance(data, dict)
                    and "patterns" in data
                ):
                    for pat in data["patterns"]:
                        counts["patterns"] += 1
                        pid = pat.get("id", "<missing>")
                        if pid in seen_pattern_ids:
                            errors.append(
                                f"[DUPLICATE_PATTERN_ID] {pid} in {path.relative_to(REPO_ROOT)}"
                            )
                        seen_pattern_ids.add(pid)
                        missing = [
                            field
                            for field in REQUIRED_PATTERN_FIELDS
                            if field not in pat or pat[field] in (None, "", [])
                        ]
                        if missing:
                            errors.append(
                                f"[INCOMPLETE_PATTERN] {pid} in {path.relative_to(REPO_ROOT)} "
                                f"missing fields: {', '.join(missing)}"
                            )
            except Exception as exc:  # noqa: BLE001
                errors.append(f"[INVALID_YAML] {path.relative_to(REPO_ROOT)}: {exc}")

        for path in sorted(base.rglob("*.csv")):
            counts["csv"] += 1
            raw = path.read_bytes()
            if raw.startswith(b"\xef\xbb\xbf"):
                errors.append(
                    f"[CSV_UTF8_BOM] {path.relative_to(REPO_ROOT)} must be UTF-8 without BOM"
                )
            try:
                with path.open("r", encoding="utf-8", newline="") as handle:
                    rows = list(csv.reader(handle))
                if len(rows) < 2:
                    errors.append(
                        f"[CSV_TOO_SHORT] {path.relative_to(REPO_ROOT)} must contain header and data"
                    )
                else:
                    width = len(rows[0])
                    for idx, row in enumerate(rows[1:], start=2):
                        if len(row) != width:
                            errors.append(
                                f"[CSV_COLUMN_MISMATCH] {path.relative_to(REPO_ROOT)}:{idx} "
                                f"expected {width} cols, found {len(row)}"
                            )
            except Exception as exc:  # noqa: BLE001
                errors.append(f"[INVALID_CSV] {path.relative_to(REPO_ROOT)}: {exc}")

    return counts


def validate_profiles_r01(errors: list[str]) -> int:
    profiles_dir = REPO_ROOT / "profiles" / "examples"
    if not profiles_dir.is_dir():
        errors.append("[MISSING_PROFILES] profiles/examples/ directory not found")
        return 0

    required_policy_keys = {
        "local_deterministic_execution",
        "approved_model_inference_destinations",
        "enterprise_system_connectivity",
        "web_access",
        "arbitrary_external_tool_execution",
    }
    checked = 0
    for profile_file in sorted(profiles_dir.glob("*/profile.yaml")):
        checked += 1
        data = yaml.safe_load(profile_file.read_text(encoding="utf-8"))
        policy = data.get("execution_and_network_policy", {})
        missing_keys = required_policy_keys - set(policy.keys())
        if missing_keys:
            errors.append(
                f"[PROFILE_R01_INCOMPLETE] {profile_file.relative_to(REPO_ROOT)} "
                f"missing execution_and_network_policy keys: {sorted(missing_keys)}"
            )
        if data.get("profile_id") == "synthetic-agentic":
            if policy.get("web_access", {}).get("status") != "forbidden":
                errors.append(
                    "[PROFILE_R01_VIOLATION] synthetic-agentic must forbid unrestricted web_access"
                )
            if policy.get("enterprise_system_connectivity", {}).get("status") != "forbidden":
                errors.append(
                    "[PROFILE_R01_VIOLATION] synthetic-agentic must forbid enterprise_system_connectivity"
                )
            if policy.get("arbitrary_external_tool_execution", {}).get("status") != "forbidden":
                errors.append(
                    "[PROFILE_R01_VIOLATION] synthetic-agentic must forbid arbitrary_external_tool_execution"
                )
    return checked


def validate_skills_per_directory_r03(errors: list[str]) -> tuple[int, str]:
    """R03: Validate each Agent Skill directory individually when present.

    Handles the absence of skills cleanly during the A1 foundation increment.
    """
    if not SKILLS_DIR.is_dir():
        return 0, "no_skills_directory (expected in A1 foundation increment)"

    skill_dirs = sorted(
        d for d in SKILLS_DIR.iterdir() if d.is_dir() and (d / "SKILL.md").is_file()
    )
    if not skill_dirs:
        return 0, "no_skills_present (expected in A1 foundation increment)"

    validator = shutil.which("skills-ref")
    if validator is None:
        errors.append(
            "[MISSING_SKILLS_REF] Agent Skills exist under framework/skills/ "
            "but `skills-ref` CLI is not installed on PATH"
        )
        return len(skill_dirs), "missing_skills_ref"

    for skill_dir in skill_dirs:
        result = subprocess.run(
            [validator, "validate", str(skill_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            errors.append(
                f"[INVALID_SKILL] {skill_dir.relative_to(REPO_ROOT)}: "
                f"{(result.stderr or result.stdout).strip()}"
            )

    return len(skill_dirs), "validated_individually"


def validate_conception_untouched(base_ref: str | None, errors: list[str]) -> str:
    if not base_ref:
        return "skipped (no --base-ref)"
    result = subprocess.run(
        ["git", "diff", "--name-only", base_ref, "--", "docs/design/conception/"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return f"skipped (git diff against {base_ref} unavailable)"
    changed = [line for line in result.stdout.splitlines() if line.strip()]
    if changed:
        errors.append(
            "[CONCEPTION_MODIFIED] Frozen archive docs/design/conception/ was modified: "
            + ", ".join(changed[:5])
        )
        return f"FAILED ({len(changed)} files modified)"
    return f"clean against {base_ref}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Static repository validator (A1-01)")
    parser.add_argument(
        "--base-ref",
        default="main",
        help="Git ref to verify docs/design/conception/ remains unmodified (default: main)",
    )
    args = parser.parse_args()

    errors: list[str] = []

    md_count, links_count, refs_count = validate_markdown_links_and_refs(errors)
    struct_counts = validate_structured_files(errors)
    profiles_count = validate_profiles_r01(errors)
    skills_count, skills_status = validate_skills_per_directory_r03(errors)
    conception_status = validate_conception_untouched(args.base_ref, errors)

    summary = {
        "markdown_files_checked": md_count,
        "relative_links_checked": links_count,
        "design_refs_checked": refs_count,
        "structured_files_checked": struct_counts,
        "profiles_checked_r01": profiles_count,
        "skills_checked_r03": {"count": skills_count, "status": skills_status},
        "conception_archive_status": conception_status,
        "error_count": len(errors),
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    if errors:
        print("\nValidation failures:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
