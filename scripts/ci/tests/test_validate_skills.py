#!/usr/bin/env python3
"""Regression tests for scripts/ci/validate_skills.py (R03 & R05).

All synthetic skill fixtures are created exclusively inside
`tempfile.TemporaryDirectory()` and destroyed after each test so they can
NEVER be mistaken for actual A2 deliverables under `framework/skills/`.
"""

from __future__ import annotations

import pathlib
import shutil
import stat
import sys
import tempfile
import unittest

CI_DIR = pathlib.Path(__file__).resolve().parents[1]
if str(CI_DIR) not in sys.path:
    sys.path.insert(0, str(CI_DIR))

import validate_skills  # noqa: E402


VALID_SKILL_TEMPLATE = """---
name: {name}
description: Synthetic temporary test fixture for CI validation only.
---

# {name}

Temporary fixture generated inside unittest TemporaryDirectory.
"""

INVALID_SKILL_MISSING_DESCRIPTION = """---
name: broken-skill
---

# broken-skill

Missing required `description` frontmatter field.
"""

STUB_VALIDATOR_SOURCE = """#!/usr/bin/env python3
import pathlib
import re
import sys

if len(sys.argv) != 3 or sys.argv[1] != "validate":
    print("usage: validator validate <skill_dir>", file=sys.stderr)
    sys.exit(2)

skill_dir = pathlib.Path(sys.argv[2])
skill_md = skill_dir / "SKILL.md"
if not skill_md.is_file():
    print("Missing SKILL.md", file=sys.stderr)
    sys.exit(1)

text = skill_md.read_text(encoding="utf-8")
m = re.match(r"^---\\n(.*?)\\n---\\n", text, flags=re.DOTALL)
if not m:
    print("Missing YAML frontmatter", file=sys.stderr)
    sys.exit(1)

fields = {}
for line in m.group(1).splitlines():
    if ":" in line:
        k, v = line.split(":", 1)
        fields[k.strip()] = v.strip()

errors = []
name = fields.get("name", "")
desc = fields.get("description", "")
if not name:
    errors.append("Missing required field: name")
elif name != skill_dir.name:
    errors.append(f"Skill name {name!r} does not match directory {skill_dir.name!r}")
if not desc:
    errors.append("Missing required field: description")

if errors:
    for err in errors:
        print(err, file=sys.stderr)
    sys.exit(1)

print(f"Valid skill: {skill_dir}")
sys.exit(0)
"""


class TestValidateSkillsR05(unittest.TestCase):
    """Covers zero skills (A1), 1 valid skill, multiple valid skills, and invalid skills."""

    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory(prefix="skills-ci-test-")
        self.root = pathlib.Path(self._tmpdir.name)
        real_skills_ref = shutil.which("skills-ref")
        if real_skills_ref:
            self.validator_cmd = real_skills_ref
        else:
            stub = self.root / "stub-skills-ref"
            stub.write_text(STUB_VALIDATOR_SOURCE, encoding="utf-8")
            stub.chmod(stub.stat().st_mode | stat.S_IXUSR)
            self.validator_cmd = str(stub)

    def tearDown(self) -> None:
        self._tmpdir.cleanup()

    def _create_skill(self, skills_root: pathlib.Path, name: str, content: str) -> pathlib.Path:
        sdir = skills_root / name
        sdir.mkdir(parents=True, exist_ok=True)
        (sdir / "SKILL.md").write_text(content, encoding="utf-8")
        return sdir

    def test_zero_skills_missing_directory_passes_for_a1(self) -> None:
        missing_dir = self.root / "framework" / "skills"
        summary, errors = validate_skills.validate_skills_dir(
            missing_dir, validator_cmd=self.validator_cmd
        )
        self.assertEqual(errors, [])
        self.assertEqual(summary["skills_count"], 0)
        self.assertIn("no_skills_directory", summary["status"])

    def test_zero_skills_empty_directory_passes_for_a1(self) -> None:
        empty_dir = self.root / "empty-skills"
        empty_dir.mkdir(parents=True)
        summary, errors = validate_skills.validate_skills_dir(
            empty_dir, validator_cmd=self.validator_cmd
        )
        self.assertEqual(errors, [])
        self.assertEqual(summary["skills_count"], 0)
        self.assertIn("no_skills_present", summary["status"])

    def test_one_valid_synthetic_skill_passes(self) -> None:
        skills_dir = self.root / "one-skill"
        self._create_skill(
            skills_dir,
            "synthetic-fixture-one",
            VALID_SKILL_TEMPLATE.format(name="synthetic-fixture-one"),
        )
        summary, errors = validate_skills.validate_skills_dir(
            skills_dir, validator_cmd=self.validator_cmd
        )
        self.assertEqual(errors, [])
        self.assertEqual(summary["skills_count"], 1)
        self.assertEqual(summary["status"], "validated_individually")
        self.assertEqual([d["skill_dir"] for d in summary["validated_dirs"]], ["synthetic-fixture-one"])

    def test_multiple_valid_synthetic_skills_validated_individually(self) -> None:
        skills_dir = self.root / "multi-skills"
        names = ["synthetic-alpha", "synthetic-beta", "synthetic-gamma"]
        for name in names:
            self._create_skill(skills_dir, name, VALID_SKILL_TEMPLATE.format(name=name))
        summary, errors = validate_skills.validate_skills_dir(
            skills_dir, validator_cmd=self.validator_cmd
        )
        self.assertEqual(errors, [])
        self.assertEqual(summary["skills_count"], 3)
        self.assertEqual(summary["status"], "validated_individually")
        self.assertEqual([d["skill_dir"] for d in summary["validated_dirs"]], names)

    def test_invalid_skill_causes_validation_failure(self) -> None:
        skills_dir = self.root / "mixed-skills"
        self._create_skill(
            skills_dir,
            "synthetic-valid",
            VALID_SKILL_TEMPLATE.format(name="synthetic-valid"),
        )
        self._create_skill(
            skills_dir,
            "broken-skill",
            INVALID_SKILL_MISSING_DESCRIPTION,
        )
        summary, errors = validate_skills.validate_skills_dir(
            skills_dir, validator_cmd=self.validator_cmd
        )
        self.assertEqual(summary["status"], "validation_failed")
        self.assertEqual(summary["skills_count"], 2)
        self.assertTrue(any("[INVALID_SKILL] broken-skill" in e for e in errors), errors)

    def test_stray_directory_without_skill_md_fails(self) -> None:
        skills_dir = self.root / "stray-skills"
        (skills_dir / "orphan-folder").mkdir(parents=True)
        summary, errors = validate_skills.validate_skills_dir(
            skills_dir, validator_cmd=self.validator_cmd
        )
        self.assertTrue(any("[STRAY_SKILL_DIR]" in e for e in errors), errors)
        self.assertGreater(summary["error_count"], 0)

    def test_missing_validator_fails_when_skills_exist(self) -> None:
        skills_dir = self.root / "missing-bin"
        self._create_skill(
            skills_dir,
            "synthetic-one",
            VALID_SKILL_TEMPLATE.format(name="synthetic-one"),
        )
        summary, errors = validate_skills.validate_skills_dir(
            skills_dir, validator_cmd="nonexistent-skills-ref-binary-xyz"
        )
        self.assertEqual(summary["status"], "missing_validator")
        self.assertTrue(any("[MISSING_VALIDATOR]" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
