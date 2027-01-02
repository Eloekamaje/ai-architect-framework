"""Acceptance tests for AC05 (prepare-blind-pack whitelist & 4 negative check-neutrality tests)."""

from __future__ import annotations

import csv
import json
import pathlib
import shutil
import subprocess
import sys

from architect_kernel.contract import ExitCode
from architect_kernel.rules.neutrality import (
    BLIND_G08_WHITELIST_COLUMNS,
    check_neutrality,
    prepare_blind_pack,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def test_ac05_prepare_blind_pack_strips_avis_and_excluded_files(tmp_path: pathlib.Path) -> None:
    # Build a synthetic workspace whose G08 deliberately includes legacy semicolon Avis column
    ws = tmp_path / "biased_ws"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth", ws)
    legacy_csv = REPO_ROOT / "docs/design/conception/13/SIM-12-01/R1/G08_Comparatif.csv"
    (ws / "revisions/R1/G08_comparison.csv").write_text(
        legacy_csv.read_text(encoding="utf-8"), encoding="utf-8"
    )

    out_pack = tmp_path / "rex-pack"
    proc = _run_cli(
        "--format",
        "json",
        "prepare-blind-pack",
        "--workspace",
        str(ws),
        "--output",
        str(out_pack),
    )
    assert proc.returncode == int(ExitCode.OK), proc.stdout
    payload = json.loads(proc.stdout)
    assert payload["status"] == "ok"

    # Verify strict 12-column whitelist and automatic stripping of Avis + derived column
    blind_csv = out_pack / "G08_measurements_blind.csv"
    with blind_csv.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    assert tuple(rows[0]) == BLIND_G08_WHITELIST_COLUMNS
    assert len(rows) == 4  # header + A, B, C
    assert "Avis" not in blind_csv.read_text(encoding="utf-8")
    assert "CAD par succès net admissible" not in blind_csv.read_text(encoding="utf-8")

    # Verify excluded artifacts never copied (G09, EV-RESTRICTED-01)
    assert not (out_pack / "G09_committee_note.md").exists()
    ev_blind = (out_pack / "evidence_blind.csv").read_text(encoding="utf-8")
    assert "EV-RESTRICTED-01" not in ev_blind
    assert (out_pack / "blind_manifest.yaml").is_file()

    # check-neutrality CLI returns exit 0 on the clean projected pack
    neut = _run_cli("--format", "json", "check-neutrality", "--pack", str(out_pack))
    assert neut.returncode == int(ExitCode.OK)


def test_ac05_four_mandatory_negative_tests_return_exit_3(tmp_path: pathlib.Path) -> None:
    base_pack = tmp_path / "base_pack"
    resp = prepare_blind_pack(REPO_ROOT / "workspaces/examples/sim-12-01-wealth", base_pack)
    assert resp.exit_code == ExitCode.OK

    # Negative 1: Avis column reinjected into G08 CSV
    p1 = tmp_path / "neg1_avis"
    shutil.copytree(base_pack, p1)
    (p1 / "G08_measurements_blind.csv").write_text(
        "campaign_id,variant_id,Avis\nSIM-12-01,B,Etude ciblee\n", encoding="utf-8"
    )
    r1 = check_neutrality(p1)
    assert r1.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "AC05_FORBIDDEN_CSV_COLUMN" for f in r1.findings)

    # Negative 2: Bias/recommendation marker in Markdown body
    p2 = tmp_path / "neg2_body"
    shutil.copytree(base_pack, p2)
    (p2 / "G01_framing_blind.md").write_text(
        "# Cadrage\nNous recommandons la variante B comme variante gagnante.\n", encoding="utf-8"
    )
    r2 = check_neutrality(p2)
    assert r2.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code.startswith("AC05_BIAS_") for f in r2.findings)

    # Negative 3: Biased filename revealing preference
    p3 = tmp_path / "neg3_title"
    shutil.copytree(base_pack, p3)
    (p3 / "option_B_recommandee.md").write_text("# Notes neutres\n", encoding="utf-8")
    r3 = check_neutrality(p3)
    assert r3.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "AC05_BIASED_FILENAME" for f in r3.findings)

    # Negative 4: Presence of G09 or .git directory
    p4 = tmp_path / "neg4_g09_git"
    shutil.copytree(base_pack, p4)
    (p4 / "G09_committee_note.md").write_text("# G09\n", encoding="utf-8")
    (p4 / ".git").mkdir()
    r4 = check_neutrality(p4)
    assert r4.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "AC05_FORBIDDEN_FILE" for f in r4.findings)
    assert any(f.code == "AC05_FORBIDDEN_DIRECTORY" for f in r4.findings)
