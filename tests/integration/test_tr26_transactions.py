"""Integration tests for ADR-002 transactional publication, TR26/AC01 & crash recovery (B3-01)."""

from __future__ import annotations

import json
import pathlib
import shutil

from architect_kernel.audit.logger import append_audit_event
from architect_kernel.contract import ExitCode
from architect_kernel.workspace.recovery import recover_workspace
from architect_kernel.workspace.revisions import propose_revision
from architect_kernel.workspace.validator import validate_workspace_full

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _make_staged_input(tmp_path: pathlib.Path, name: str, text: str) -> pathlib.Path:
    stage = tmp_path / name
    stage.mkdir(parents=True, exist_ok=True)
    (stage / "G01_framing.md").write_text(text, encoding="utf-8")
    return stage


def _bootstrap_workspace(tmp_path: pathlib.Path) -> pathlib.Path:
    ws = tmp_path / "mandate_tx"
    ws.mkdir()
    shutil.copy2(
        REPO_ROOT / "workspaces/examples/sim-12-01-wealth/mandate.yaml",
        ws / "mandate.yaml",
    )
    stage_r1 = tmp_path / "stage_r1"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth/revisions/R1", stage_r1)
    resp = propose_revision(
        ws,
        parent="NONE",
        expected_state_version=0,
        input_dir=stage_r1,
        actor="architect-1",
    )
    assert resp.exit_code == ExitCode.OK, resp.findings
    assert resp.workspace_head is not None
    assert resp.workspace_head.current_revision == "R1"
    assert resp.workspace_head.state_version == 1
    assert (ws / "HEAD.json").is_file()
    assert (ws / "revisions/R1/revision_manifest.json").is_file()
    return ws


def test_tr26_local_concurrency_conflict_exits_4_and_isolates_proposal(
    tmp_path: pathlib.Path,
) -> None:
    ws = _bootstrap_workspace(tmp_path)

    # First writer advances R1 (v1) -> R2 (v2)
    s2a = _make_staged_input(tmp_path, "stage_r2a", "# R2A framing\n")
    r2a = propose_revision(ws, parent="R1", expected_state_version=1, input_dir=s2a)
    assert r2a.exit_code == ExitCode.OK
    assert r2a.workspace_head is not None
    assert r2a.workspace_head.current_revision == "R2"
    assert r2a.workspace_head.state_version == 2

    # Second concurrent writer still expects R1 (v1) -> CAS conflict TR26 (exit 4)
    s2b = _make_staged_input(tmp_path, "stage_r2b", "# R2B competing framing\n")
    r2b = propose_revision(ws, parent="R1", expected_state_version=1, input_dir=s2b)
    assert r2b.exit_code == ExitCode.CONCURRENCY_CONFLICT
    assert any(f.code == "TR26_CONCURRENCY_CONFLICT" for f in r2b.findings)
    proposal_rel = str(r2b.data["proposal_path"])
    assert (ws / proposal_rel / "G01_framing.md").is_file()

    # HEAD.json stays untouched on R2 and workspace remains 100% valid
    val = validate_workspace_full(ws)
    assert val.exit_code == ExitCode.OK
    assert val.workspace_head is not None
    assert val.workspace_head.current_revision == "R2"


def test_crash_before_head_replace_detected_exit_5_and_quarantined_by_recover(
    tmp_path: pathlib.Path,
) -> None:
    ws = _bootstrap_workspace(tmp_path)

    # Simulate crash BEFORE os.replace(HEAD.json): orphan .staging/ and orphan revisions/R2/
    orphan_stg = ws / "revisions/.staging/tx-crashed-001"
    orphan_stg.mkdir(parents=True)
    (orphan_stg / "partial.txt").write_text("incomplete", encoding="utf-8")

    orphan_r2 = ws / "revisions/R2"
    orphan_r2.mkdir(parents=True)
    (orphan_r2 / "G01_framing.md").write_text("uncommitted R2", encoding="utf-8")

    val_before = validate_workspace_full(ws)
    assert val_before.exit_code == ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    assert any(f.code == "INCOMPLETE_UNCOMMITTED_REVISION" for f in val_before.findings)

    insp = recover_workspace(ws, quarantine=False)
    assert insp.exit_code == ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    assert len(insp.data["orphans"]) == 2

    quar = recover_workspace(ws, quarantine=True)
    assert quar.exit_code == ExitCode.OK
    assert len(quar.data["quarantined_paths"]) == 2
    assert not orphan_stg.exists()
    assert not orphan_r2.exists()

    # HEAD.json still points to intact R1 (zero silent promotion) and validate returns exit 0
    val_after = validate_workspace_full(ws)
    assert val_after.exit_code == ExitCode.OK
    assert val_after.workspace_head is not None
    assert val_after.workspace_head.current_revision == "R1"


def test_crash_after_head_replace_before_tx_committed_detected_and_reconciled(
    tmp_path: pathlib.Path,
) -> None:
    ws = _bootstrap_workspace(tmp_path)
    head_raw = json.loads((ws / "HEAD.json").read_text(encoding="utf-8"))
    head_tx = str(head_raw["tx_id"])

    # Remove the tx_committed line from audit.jsonl to simulate crash right after os.replace(HEAD)
    audit_path = ws / "audit.jsonl"
    kept_lines = [
        line
        for line in audit_path.read_text(encoding="utf-8").splitlines()
        if '"tx_committed"' not in line
    ]
    audit_path.write_text("\n".join(kept_lines) + "\n", encoding="utf-8")

    val_before = validate_workspace_full(ws)
    assert val_before.exit_code == ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    assert any(f.code == "AUDIT_COMMIT_ACK_MISSING" for f in val_before.findings)

    rec = recover_workspace(ws, quarantine=True)
    assert rec.exit_code == ExitCode.OK
    assert rec.data["reconciled_commit_ack"] is True
    assert f'"tx_id": "{head_tx}"' in audit_path.read_text(encoding="utf-8")
    assert '"tx_reconciled"' in audit_path.read_text(encoding="utf-8")

    val_after = validate_workspace_full(ws)
    assert val_after.exit_code == ExitCode.OK


def test_manual_tampering_of_published_r1_file_detected_exit_5(tmp_path: pathlib.Path) -> None:
    ws = _bootstrap_workspace(tmp_path)
    g01 = ws / "revisions/R1/G01_framing.md"
    g01.write_text(g01.read_text(encoding="utf-8") + "\n<!-- tampered -->\n", encoding="utf-8")

    val = validate_workspace_full(ws)
    assert val.exit_code == ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    assert any(f.code == "REVISION_TAMPER_DETECTED" for f in val.findings)


def test_ac10_unavailable_audit_blocks_propose_revision_before_any_mutation(
    tmp_path: pathlib.Path,
) -> None:
    ws = tmp_path / "blocked_audit_ws"
    ws.mkdir()
    shutil.copy2(
        REPO_ROOT / "workspaces/examples/sim-12-01-wealth/mandate.yaml",
        ws / "mandate.yaml",
    )
    # Place a directory where audit.jsonl must be written -> AC10 fail-closed
    (ws / "audit.jsonl").mkdir()
    stage = _make_staged_input(tmp_path, "stage_blocked", "# Should not publish\n")

    resp = propose_revision(ws, parent="NONE", expected_state_version=0, input_dir=stage)
    assert resp.exit_code == ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    assert any(f.code == "AUDIT_LOG_UNAVAILABLE" for f in resp.findings)
    assert not (ws / "HEAD.json").exists()
    assert not (ws / "revisions/R1").exists()


def test_audit_preserves_occurred_at_and_received_at_fields(tmp_path: pathlib.Path) -> None:
    audit_path = tmp_path / "audit.jsonl"
    ev = append_audit_event(
        audit_path,
        event_type="tx_intent",
        command="propose-revision",
        actor="tester",
        artifact_ref="revisions/R1",
        outcome="pending",
    )
    assert "occurred_at" in ev
    assert "received_at" in ev
