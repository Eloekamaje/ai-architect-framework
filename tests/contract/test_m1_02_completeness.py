"""Contract completeness tests for MVP-1A M1-02 (14 playbooks, G01-G13+H01, 12 SKL)."""

from __future__ import annotations

import pathlib
import re

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
AWS_PROVIDER_TERMS_RE = re.compile(
    r"\b("
    r"amazon\s+bedrock|bedrock|agentcore|opensearch|cloudwatch|privatelink|"
    r"well-architected|step\s+functions|sagemaker|dynamodb|aws\s+kms|cloudtrail"
    r")\b",
    re.IGNORECASE,
)


def test_m1_02_all_14_playbooks_exist_and_are_provider_neutral() -> None:
    """PB-01..PB-14 must all exist under framework/playbooks/ with zero AWS vendor lock-in."""
    pb_root = REPO_ROOT / "framework/playbooks"
    assert (pb_root / "README.md").is_file()
    for idx in range(1, 15):
        pb_file = pb_root / f"PB-{idx:02d}.md"
        assert pb_file.is_file(), f"Missing playbook {pb_file}"
        text = pb_file.read_text(encoding="utf-8")
        assert len(text.strip()) > 100
        assert AWS_PROVIDER_TERMS_RE.search(text) is None, (
            f"Provider-specific term found in neutral playbook {pb_file.name}"
        )


def test_m1_02_all_14_canonical_templates_exist_with_proposed_status_and_no_g10_collision() -> None:
    """G01..G13 + H01 must all exist; G10 is trajectory and H01 is handover."""
    tpl_root = REPO_ROOT / "framework/templates"
    expected_md = [
        "G01_framing.md",
        "G02_solution.md",
        "G03_reference.md",
        "G04_adr.md",
        "G05_views.md",
        "G06_risks.md",
        "G07_evaluation.md",
        "G09_committee_note.md",
        "G10_trajectory.md",
        "G11_rfc.md",
        "G12_autonomy.md",
        "G13_followup.md",
        "H01_handover.md",
    ]
    assert (tpl_root / "G08_comparison.csv").is_file()
    for name in expected_md:
        fpath = tpl_root / name
        assert fpath.is_file(), f"Missing template {name}"
        text = fpath.read_text(encoding="utf-8")
        assert 'status: "proposed"' in text
        assert AWS_PROVIDER_TERMS_RE.search(text) is None


def test_m1_02_skills_index_covers_all_12_atomic_skills_t01_to_t17_and_i01_to_i12() -> None:
    """skills-index.yaml must map SKL-01..SKL-12 cleanly to real skills, playbooks & templates."""
    idx_path = REPO_ROOT / "framework/catalogs/skills-index.yaml"
    raw = yaml.safe_load(idx_path.read_text(encoding="utf-8"))
    items = raw["atomic_skills"]
    assert len(items) == 12

    seen_skl: set[str] = set()
    seen_activities: set[str] = set()
    seen_contracts: set[str] = set()
    seen_playbooks: set[str] = set()

    for entry in items:
        seen_skl.add(entry["skill_id"])
        skill_dir = REPO_ROOT / "framework/skills" / entry["executable_skill"]
        assert (skill_dir / "SKILL.md").is_file(), f"Missing skill {entry['executable_skill']}"
        for pb_id in entry["playbooks"]:
            assert (REPO_ROOT / "framework/playbooks" / f"{pb_id}.md").is_file()
            seen_playbooks.add(pb_id)
        seen_activities.update(entry["activities"])
        seen_contracts.update(entry["contracts"])

    assert seen_skl == {f"SKL-{i:02d}" for i in range(1, 13)}
    assert seen_playbooks == {f"PB-{i:02d}" for i in range(1, 15)}
    assert seen_contracts == {f"I{i:02d}" for i in range(1, 13)}
    assert seen_activities == {f"T{i:02d}" for i in range(1, 18)} | {"X01"}
