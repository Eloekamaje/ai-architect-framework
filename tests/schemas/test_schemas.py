"""Positive and negative tests for all 7 Draft 2020-12 JSON Schemas (B1-02)."""

from __future__ import annotations

import pathlib
from typing import Any

import pytest
import yaml

from architect_kernel.contract import CliResponse, ExitCode, Finding, WorkspaceHead
from architect_kernel.schemas import (
    KNOWN_SCHEMAS,
    load_evidence_csv_as_records,
    load_schema,
    validate_against_schema,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _valid_evidence_record() -> dict[str, Any]:
    return {
        "evidence_ref": "EX-17",
        "subject": "Exception case EX-17",
        "availability": "present",
        "completeness": "complete",
        "covered_scope": "exception_case_EX_17",
        "uncovered_scope": "none",
        "temporal_validity": "valid",
        "validity_interval": {
            "start": "2026-12-20T10:00:00-05:00",
            "end": "2026-12-20T12:00:00-05:00",
            "start_inclusive": True,
            "end_inclusive": False,
        },
        "authorization": "authorized",
        "redact_existence_for_unauthorized": False,
        "provenance": "synthetic_exercise",
    }


def _valid_decision_record() -> dict[str, Any]:
    return {
        "decision_id": "DEC-001",
        "mandate_id": "SIM-12-01",
        "revision_id": "R1",
        "act_5l": "L22",
        "status": "approved_with_conditions",
        "actor_id": "synthetic-architecture-authority",
        "scope": "Authorize targeted comparison of B vs A+ on synthetic corpus only.",
        "decision_statement": "Approved for targeted comparison; no vendor or pilot authorized.",
        "conditions": ["Measure A+ non-AI glossary baseline before any architecture choice."],
        "decided_at": "2026-12-20T11:30:00-05:00",
        "evidence_refs": ["EV-SIM-A", "EV-SIM-B"],
    }


def test_all_seven_schemas_load_and_pass_draft_2020_12_meta_check() -> None:
    assert len(KNOWN_SCHEMAS) == 7
    for name in KNOWN_SCHEMAS:
        schema = load_schema(name)
        assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"


def test_real_profiles_and_sim1201_workspace_pass_schemas() -> None:
    for profile_rel in (
        "profiles/examples/synthetic-manual/profile.yaml",
        "profiles/examples/synthetic-agentic/profile.yaml",
    ):
        prof_path = REPO_ROOT / profile_rel
        data = yaml.safe_load(prof_path.read_text(encoding="utf-8"))
        assert validate_against_schema(data, "profile", profile_rel) == []

    mandate_path = REPO_ROOT / "workspaces/examples/sim-12-01-wealth/mandate.yaml"
    mandate_data = yaml.safe_load(mandate_path.read_text(encoding="utf-8"))
    assert validate_against_schema(mandate_data, "mandate", "mandate.yaml") == []

    ev_csv = REPO_ROOT / "workspaces/examples/sim-12-01-wealth/revisions/R1/evidence.csv"
    records = load_evidence_csv_as_records(ev_csv)
    assert len(records) == 5
    for rec in records:
        assert validate_against_schema(rec, "evidence", rec["evidence_ref"]) == []


def test_evidence_schema_accepts_valid_5d_and_partial_scope() -> None:
    assert validate_against_schema(_valid_evidence_record(), "evidence", "EX-17") == []

    partial = _valid_evidence_record()
    partial["completeness"] = "partial"
    partial["covered_scope"] = "standards"
    partial["uncovered_scope"] = "exceptions_and_revocation"
    assert validate_against_schema(partial, "evidence", "EV-PARTIAL") == []


@pytest.mark.parametrize(
    "missing_dim",
    ["availability", "completeness", "temporal_validity", "authorization", "provenance"],
)
def test_evidence_schema_rejects_missing_any_of_5_dimensions(missing_dim: str) -> None:
    rec = _valid_evidence_record()
    del rec[missing_dim]
    findings = validate_against_schema(rec, "evidence", "EV-MISSING")
    assert findings


def test_evidence_schema_rejects_partial_without_covered_or_uncovered_scope() -> None:
    rec = _valid_evidence_record()
    rec["completeness"] = "partial"
    rec["covered_scope"] = "standards"
    rec["uncovered_scope"] = "none"
    findings = validate_against_schema(rec, "evidence", "EV-BAD-PARTIAL")
    assert findings

    rec2 = _valid_evidence_record()
    rec2["completeness"] = "partial"
    rec2["covered_scope"] = None
    rec2["uncovered_scope"] = "revocation"
    assert validate_against_schema(rec2, "evidence", "EV-BAD-PARTIAL-2")


def test_evidence_schema_rejects_timezone_less_timestamp_and_inverted_interval() -> None:
    no_tz = _valid_evidence_record()
    no_tz["validity_interval"]["start"] = "2026-12-20T10:00:00"
    assert validate_against_schema(no_tz, "evidence", "EV-NO-TZ")

    inverted = _valid_evidence_record()
    inverted["validity_interval"]["start"] = "2026-12-20T12:00:00-05:00"
    inverted["validity_interval"]["end"] = "2026-12-20T12:00:00-05:00"
    findings = validate_against_schema(inverted, "evidence", "EV-INVERTED")
    assert any(f.code == "INVALID_TEMPORAL_INTERVAL" for f in findings)


def test_head_and_revision_manifest_schemas() -> None:
    digest = "a" * 64
    head = {
        "current_revision": "R1",
        "state_version": 1,
        "manifest_sha256": digest,
        "published_at": "2026-12-20T12:00:00-05:00",
        "tx_id": "tx-0001",
        "audit_intent_id": "aud-0001",
        "previous_head_sha256": None,
    }
    assert validate_against_schema(head, "head", "HEAD.json") == []

    bad_head = dict(head)
    bad_head["published_at"] = "2026-12-20 12:00:00"
    assert validate_against_schema(bad_head, "head", "HEAD.json")

    manifest = {
        "mandate_id": "SIM-12-01",
        "revision_id": "R1",
        "parent_revision": None,
        "state_version": 1,
        "tx_id": "tx-0001",
        "created_at": "2026-12-20T12:00:00-05:00",
        "decisions_snapshot_sha256": "b" * 64,
        "files": {"G01_framing.md": "c" * 64},
    }
    assert validate_against_schema(manifest, "revision_manifest", "revision_manifest.json") == []

    bad_manifest = dict(manifest)
    bad_manifest["files"] = {"G01_framing.md": "not-a-sha256"}
    assert validate_against_schema(bad_manifest, "revision_manifest", "revision_manifest.json")


@pytest.mark.parametrize("ambiguous_ok", ["OK", "ok!", "Go pilote", "oui", "LGTM"])
def test_decision_schema_rejects_ambiguous_ok_tr24_ac09(ambiguous_ok: str) -> None:
    assert validate_against_schema(_valid_decision_record(), "decision", "DEC-001") == []
    bad = _valid_decision_record()
    bad["decision_statement"] = ambiguous_ok
    assert validate_against_schema(bad, "decision", "DEC-BAD")


def test_cli_response_v1_schema_validates_all_exit_codes() -> None:
    for code in ExitCode:
        resp = CliResponse(
            command="validate",
            exit_code=code,
            workspace_head=WorkspaceHead(
                current_revision="R1", state_version=1, manifest_sha256="d" * 64
            ),
            data={"sample": True},
            findings=[
                Finding(
                    code="SAMPLE_FINDING",
                    severity="info" if code == ExitCode.OK else "blocking",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref="mandate.yaml",
                    message="Sample finding message.",
                )
            ],
        )
        assert validate_against_schema(resp.to_dict(), "cli_response_v1", "stdout") == []
