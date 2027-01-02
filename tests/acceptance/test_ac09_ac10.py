"""Acceptance tests for AC09 (TR24 decisions) & AC10 (I10 audit.jsonl fail-closed)."""

from __future__ import annotations

import json
import pathlib
from typing import Any

import pytest

from architect_kernel.audit.logger import AuditUnavailableError, append_audit_event
from architect_kernel.contract import ExitCode
from architect_kernel.rules.decisions import validate_decision_record


def _base_decision() -> dict[str, Any]:
    return {
        "decision_id": "DEC-010",
        "mandate_id": "SIM-12-01",
        "revision_id": "R1",
        "act_5l": "L22",
        "status": "approved_with_conditions",
        "actor_id": "synthetic-architecture-authority",
        "scope": "Targeted offline study of B vs A+ on synthetic data only.",
        "decision_statement": "Approved for bounded offline study; no pilot authorized.",
        "conditions": ["Complete EX-17 re-check and A+ baseline."],
        "decided_at": "2026-12-20T11:30:00-05:00",
        "evidence_refs": ["EV-SIM-A", "EV-SIM-B"],
    }


def test_ac09_accepts_explicit_decision_and_rejects_ambiguous_ok_with_exit_3() -> None:
    code, findings = validate_decision_record(_base_decision())
    assert code == ExitCode.OK
    assert findings == []

    for bad_stmt in ("OK", "ok!", "Go pilote", "oui", "d'accord", "LGTM"):
        bad = _base_decision()
        bad["decision_statement"] = bad_stmt
        b_code, b_findings = validate_decision_record(bad)
        assert b_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
        assert any(f.code == "TR24_AMBIGUOUS_APPROVAL_REJECTED" for f in b_findings)


def test_ac09_rejects_l22_attempting_to_open_pilot_without_l28() -> None:
    bad = _base_decision()
    bad["act_5l"] = "L22"
    bad["status"] = "approved"
    bad["decision_statement"] = "Approuvé : lancer le pilote en production dès lundi."
    code, findings = validate_decision_record(bad)
    assert code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "AC09_PILOT_REQUIRES_L28" for f in findings)


def test_ac10_audit_logger_records_occurred_and_received_at_and_fails_closed_exit_5(
    tmp_path: pathlib.Path,
) -> None:
    audit_file = tmp_path / "audit.jsonl"
    rec = append_audit_event(
        audit_file,
        event_type="tx_intent",
        command="propose-revision",
        actor="synthetic-architect",
        artifact_ref="revisions/R2",
        outcome="pending",
        occurred_at="2026-12-20T11:45:00-05:00",
        details={"tx_id": "tx-001"},
    )
    assert rec["occurred_at"] == "2026-12-20T11:45:00-05:00"
    assert "received_at" in rec
    lines = audit_file.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1
    assert json.loads(lines[0])["event_id"] == rec["event_id"]

    # AC10 fail-closed: directory at audit.jsonl path raises AuditUnavailableError (exit 5)
    bad_audit_dir = tmp_path / "blocked_audit.jsonl"
    bad_audit_dir.mkdir()
    with pytest.raises(AuditUnavailableError) as exc_info:
        append_audit_event(
            bad_audit_dir,
            event_type="tx_intent",
            command="propose-revision",
            actor="synthetic-architect",
            artifact_ref="revisions/R2",
            outcome="blocked",
        )
    assert exc_info.value.exit_code == ExitCode.AUDIT_OR_INTEGRITY_FAILURE

    # AC10 fail-closed: read-only audit file raises AuditUnavailableError (exit 5)
    ro_audit = tmp_path / "ro_audit.jsonl"
    ro_audit.write_text("", encoding="utf-8")
    ro_audit.chmod(0o444)
    try:
        with pytest.raises(AuditUnavailableError) as ro_exc:
            append_audit_event(
                ro_audit,
                event_type="tx_intent",
                command="propose-revision",
                actor="synthetic-architect",
                artifact_ref="revisions/R2",
                outcome="blocked",
            )
        assert ro_exc.value.exit_code == ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    finally:
        ro_audit.chmod(0o644)
