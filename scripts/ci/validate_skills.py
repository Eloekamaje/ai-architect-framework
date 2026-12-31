#!/usr/bin/env python3
"""Dedicated Agent Skills validator (R03 & R05).

Runs in complete isolation from `scripts/ci/validate_repo.py` so the
`static-hygiene` CI job does not depend on `skills-ref`.

Behavior:
- When `--skills-dir` does not exist or contains zero skill directories
  (expected during the A1 foundation increment), emits a clear JSON summary
  and exits 0.
- When one or more subdirectories exist under `--skills-dir`, verifies that
  each directory contains `SKILL.md` (or `skill.md`) and invokes
  `<validator-cmd> validate <skill_dir>` INDIVIDUALLY per skill directory.
- Fails with exit code 1 if any skill directory is invalid or if the
  validator binary is missing when skills are present.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import subprocess
import sys
from typing import Any


def discover_skill_dirs(skills_dir: pathlib.Path) -> tuple[list[pathlib.Path], list[pathlib.Path]]:
    """Return (valid_candidates_with_skill_md, stray_dirs_without_skill_md)."""
    if not skills_dir.is_dir():
        return [], []

    skill_dirs: list[pathlib.Path] = []
    stray_dirs: list[pathlib.Path] = []
    for child in sorted(skills_dir.iterdir()):
        if not child.is_dir() or child.name.startswith("."):
            continue
        if (child / "SKILL.md").is_file() or (child / "skill.md").is_file():
            skill_dirs.append(child)
        else:
            stray_dirs.append(child)
    return skill_dirs, stray_dirs


def validate_skills_dir(
    skills_dir: pathlib.Path,
    validator_cmd: str = "skills-ref",
) -> tuple[dict[str, Any], list[str]]:
    """Validate every Agent Skill directory individually under `skills_dir`."""
    errors: list[str] = []

    if not skills_dir.exists():
        return (
            {
                "skills_dir": str(skills_dir),
                "skills_count": 0,
                "status": "no_skills_directory (expected during A1 foundation increment)",
                "validated_dirs": [],
                "error_count": 0,
            },
            errors,
        )

    skill_dirs, stray_dirs = discover_skill_dirs(skills_dir)

    for stray in stray_dirs:
        errors.append(
            f"[STRAY_SKILL_DIR] Directory under skills root is missing SKILL.md: {stray.name}"
        )

    if not skill_dirs and not stray_dirs:
        return (
            {
                "skills_dir": str(skills_dir),
                "skills_count": 0,
                "status": "no_skills_present (expected during A1 foundation increment)",
                "validated_dirs": [],
                "error_count": 0,
            },
            errors,
        )

    resolved_cmd = (
        validator_cmd
        if pathlib.Path(validator_cmd).is_file()
        else shutil.which(validator_cmd)
    )
    if resolved_cmd is None:
        errors.append(
            f"[MISSING_VALIDATOR] Agent Skills exist under {skills_dir} "
            f"but `{validator_cmd}` is not installed on PATH"
        )
        return (
            {
                "skills_dir": str(skills_dir),
                "skills_count": len(skill_dirs),
                "status": "missing_validator",
                "validated_dirs": [],
                "error_count": len(errors),
            },
            errors,
        )

    validated_results: list[dict[str, Any]] = []
    for skill_dir in skill_dirs:
        proc = subprocess.run(
            [resolved_cmd, "validate", str(skill_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        entry = {
            "skill_dir": skill_dir.name,
            "returncode": proc.returncode,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }
        validated_results.append(entry)
        if proc.returncode != 0:
            detail = entry["stderr"] or entry["stdout"] or f"exit code {proc.returncode}"
            errors.append(f"[INVALID_SKILL] {skill_dir.name}: {detail}")

    status = "validated_individually" if not errors else "validation_failed"
    return (
        {
            "skills_dir": str(skills_dir),
            "skills_count": len(skill_dirs),
            "status": status,
            "validated_dirs": validated_results,
            "error_count": len(errors),
        },
        errors,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Dedicated per-directory Agent Skills validator (R03 & R05)"
    )
    parser.add_argument(
        "--skills-dir",
        default="framework/skills",
        help="Path to the Agent Skills root directory (default: framework/skills)",
    )
    parser.add_argument(
        "--validator-cmd",
        default="skills-ref",
        help="Validator executable to invoke as `<cmd> validate <skill_dir>` (default: skills-ref)",
    )
    args = parser.parse_args(argv)

    summary, errors = validate_skills_dir(
        pathlib.Path(args.skills_dir),
        validator_cmd=args.validator_cmd,
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    if errors:
        print("\nAgent Skills validation failures:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
