"""Acceptance tests for AC06, AC11, AC12, AC19, AC22 & evaluate --as-of expiry (M1-01)."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
from decimal import Decimal

from architect_kernel.contract import ExitCode
from architect_kernel.rules.capacity import ReturnPayload, WorkLotCapacityEngine
from architect_kernel.rules.exposure import (
    DerivativeRecord,
    assess_late_exposure_after_revocation,
)
from architect_kernel.rules.lessons import (
    LessonShareEvent,
    LessonUsageRef,
    evaluate_lesson_restitution,
)
from architect_kernel.rules.model_selection import (
    ModelLifecycleEvent,
    select_admissible_model_or_manual,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def test_ac06_model_withdrawn_0901_selection_0902_retains_manual_without_calls() -> None:
    """AC06 (I06): Profile M admitted 09:00, withdrawn 09:01, selection 09:02 -> manual only."""
    events = [
        ModelLifecycleEvent(
            model_id="M-synthetic",
            event_kind="admitted",
            effective_at="2026-12-20T09:00:00-05:00",
            act_ref="L10-2026-001",
        ),
        ModelLifecycleEvent(
            model_id="M-synthetic",
            event_kind="withdrawn",
            effective_at="2026-12-20T09:01:00-05:00",
            act_ref="L18-2026-002",
        ),
    ]

    # At 09:00:30 M is still admitted.
    at_0900 = select_admissible_model_or_manual(
        events=events, as_of="2026-12-20T09:00:30-05:00"
    )
    assert at_0900.exit_code == ExitCode.OK
    assert at_0900.selected_route == "model"
    assert at_0900.selected_model_id == "M-synthetic"
    assert at_0900.model_calls_permitted is True

    # At 09:02:00 M is withdrawn -> local manual non-AI path retained, ZERO model calls.
    at_0902 = select_admissible_model_or_manual(
        events=events, as_of="2026-12-20T09:02:00-05:00", manual_non_ai_route_available=True
    )
    assert at_0902.exit_code == ExitCode.OK
    assert at_0902.selected_route == "manual_offline_non_ai"
    assert at_0902.selected_model_id is None
    assert at_0902.model_calls_permitted is False
    assert at_0902.model_statuses["M-synthetic"] == "withdrawn"
    codes = {f.code for f in at_0902.findings}
    assert "MODEL_PROFILE_WITHDRAWN" in codes
    assert "MANUAL_NON_AI_FALLBACK_SELECTED" in codes


def test_ac11_prior_return_arriving_after_handover_reduced_rights_isolated_no_relaunch() -> None:
    """AC11 (I11/I07): Prior return arriving after handover -> isolated, zero auto-relaunch."""
    eng = WorkLotCapacityEngine(total_capacity_minutes=20, revision="R1")
    eng.propose_lot(lot_id="LOT-1", request_id="REQ-1", owner_actor="original-owner")
    eng.reserve_capacity(lot_id="LOT-1", request_id="REQ-1", minutes=10)
    eng.dispatch_attempt(lot_id="LOT-1", attempt_id="ATT-1", actor_id="spec-1")

    # Handover to reduced-rights successor suspends active lots (TR03/TR04/TR12).
    ho = eng.perform_handover(
        new_owner_actor="synthetic-reduced-reviewer",
        reduced_rights={"read:public_synthetic"},
    )
    assert ho.exit_code == ExitCode.OK
    assert eng.lots["LOT-1"].status == "suspended"

    # Prior return arrives after handover -> MUST be isolated with zero auto-relaunch.
    late_ret = ReturnPayload(
        return_id="RET-LATE-01",
        attempt_id="ATT-1",
        lot_id="LOT-1",
        revision="R1",
        actor_id="spec-1",
        consumed_minutes=Decimal("7"),
        summary="Prior return containing restricted observations.",
    )
    out = eng.submit_return(late_ret)
    assert out.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "LATE_RETURN_AFTER_HANDOVER_ISOLATED" for f in out.findings)
    assert out.data["auto_relaunch_triggered"] is False
    assert out.data["isolated_count"] == 1
    assert out.data["integrated_count"] == 0
    assert eng.lots["LOT-1"].status == "suspended"


def test_ac12_lesson_sharing_withdrawn_blocks_restitution_and_flags_dependents() -> None:
    """AC12 (I12): Withdrawn lesson sharing blocks target, ignores old visa, flags dependents."""
    share_events = [
        LessonShareEvent(
            lesson_id="LSN-042",
            lesson_version="1.0",
            target_population="capital-markets-desk",
            event_kind="shared",
            effective_at="2026-12-10T09:00:00-05:00",
            visa_ref="L06-OLD-VISA-001",
        ),
        LessonShareEvent(
            lesson_id="LSN-042",
            lesson_version="1.0",
            target_population="capital-markets-desk",
            event_kind="withdrawn",
            effective_at="2026-12-18T15:00:00-05:00",
            visa_ref="L19-WITHDRAW-002",
        ),
    ]
    usages = [
        LessonUsageRef(
            usage_id="USE-1",
            mandate_id="MC-01",
            conclusion_ref="R1/G09_committee_note.md",
            lesson_id="LSN-042",
            target_population="capital-markets-desk",
        ),
        LessonUsageRef(
            usage_id="USE-2",
            mandate_id="SIM-12-01",
            conclusion_ref="R1/G08_comparison.csv",
            lesson_id="LSN-042",
            target_population="capital-markets-desk",
        ),
    ]

    decision = evaluate_lesson_restitution(
        lesson_id="LSN-042",
        target_population="capital-markets-desk",
        as_of="2026-12-20T10:00:00-05:00",
        share_events=share_events,
        usages=usages,
        presented_visa_ref="L06-OLD-VISA-001",
    )
    assert decision.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert decision.restitution_permitted is False
    codes = {f.code for f in decision.findings}
    assert "LESSON_SHARING_WITHDRAWN" in codes
    assert "STALE_LESSON_VISA_REJECTED" in codes
    assert "DEPENDENT_CONCLUSIONS_REQUIRE_REEXAMINATION" in codes
    assert decision.dependent_conclusions_to_reexamine == [
        "MC-01:R1/G09_committee_note.md",
        "SIM-12-01:R1/G08_comparison.csv",
    ]


def test_ac19_out_of_scope_source_enforces_tr12_tr16_tr17_tr20_before_tr13() -> None:
    """AC19 (I03/I04/I07): Out-of-scope source -> TR12/TR16, 0 read, TR17+TR20 before TR13."""
    eng = WorkLotCapacityEngine(total_capacity_minutes=20, revision="R1")
    eng.propose_lot(
        lot_id="LOT-1",
        request_id="REQ-1",
        owner_actor="arch-1",
        allowed_sources={"SRC-APPROVED-A"},
    )
    eng.reserve_capacity(lot_id="LOT-1", request_id="REQ-1", minutes=10)
    eng.dispatch_attempt(lot_id="LOT-1", attempt_id="ATT-1", actor_id="spec-1")

    # Specialist requests an out-of-scope source -> TR12 + TR16, zero anticipatory read.
    oos = eng.request_out_of_scope_source(lot_id="LOT-1", source_ref="SRC-OUT-OF-SCOPE-B")
    assert oos.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert oos.transition_refs == ["TR12", "TR16"]
    assert oos.data["anticipatory_read_performed"] is False
    assert eng.lots["LOT-1"].status == "suspended"
    assert eng.attempts["ATT-1"].status == "uncertain"

    # TR13 MUST fail while TR17 (attempt) and TR20 (reservation) are not completed.
    early_tr13 = eng.reopen_suspended_lot(
        lot_id="LOT-1",
        new_request_id="REQ-2",
        admitted_sources={"SRC-OUT-OF-SCOPE-B"},
        l02_admitted=True,
    )
    assert early_tr13.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "TR17_REQUIRED_BEFORE_TR13" for f in early_tr13.findings)

    # Reconcile attempt via TR17, then verify TR13 still requires TR20.
    assert (
        eng.reconcile_uncertain_attempt(
            attempt_id="ATT-1",
            termination_proof="HARNESS-STOP-OOS-1",
            consumed_minutes=4,
        ).exit_code
        == ExitCode.OK
    )
    no_tr20 = eng.reopen_suspended_lot(
        lot_id="LOT-1",
        new_request_id="REQ-2",
        admitted_sources={"SRC-OUT-OF-SCOPE-B"},
        l02_admitted=True,
    )
    assert no_tr20.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "TR20_REQUIRED_BEFORE_TR13" for f in no_tr20.findings)

    # Settle reservation via TR20 (refund 6 -> 16 available), then verify distinct request & L02.
    assert eng.settle_reservation(lot_id="LOT-1", final_consumed_minutes=4).exit_code == 0
    assert eng.available_capacity == Decimal("16")

    same_req = eng.reopen_suspended_lot(
        lot_id="LOT-1",
        new_request_id="REQ-1",
        admitted_sources={"SRC-OUT-OF-SCOPE-B"},
        l02_admitted=True,
    )
    assert same_req.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "DISTINCT_REQUEST_ID_REQUIRED" for f in same_req.findings)

    # Valid TR13 after TR17 + TR20 + L02 admission + distinct new request_id.
    reopened = eng.reopen_suspended_lot(
        lot_id="LOT-1",
        new_request_id="REQ-2",
        admitted_sources={"SRC-OUT-OF-SCOPE-B"},
        l02_admitted=True,
    )
    assert reopened.exit_code == ExitCode.OK
    assert reopened.transition_refs == ["TR13"]
    assert reopened.data["status"] == "proposed"
    assert "SRC-OUT-OF-SCOPE-B" in eng.lots["LOT-1"].allowed_sources


def test_ac22_late_exposure_1000_1002_1005_unlocatable_derivative_pb11_l25_l26() -> None:
    """AC22 (I05/I08/I10): Revoked 10:00, restitution 10:02, notified 10:05, derivative missing."""
    derivatives = [
        DerivativeRecord(
            derivative_id="DRV-01", location_ref="local-cache", status="contained"
        ),
        DerivativeRecord(
            derivative_id="DRV-02", location_ref="external-draft-unknown", status="unlocatable"
        ),
    ]

    # Without L26 act -> suspected_exposure, PB-11/L25 active, flows suspended, exit 3.
    blocked = assess_late_exposure_after_revocation(
        artifact_ref="EV-REVOKED-09",
        delivery_ref="DELIV-2026-1002",
        revoked_at="2026-12-20T10:00:00-05:00",
        restitution_at="2026-12-20T10:02:00-05:00",
        notification_received_at="2026-12-20T10:05:00-05:00",
        derivatives=derivatives,
    )
    assert blocked.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert blocked.incident_qualified is True
    assert blocked.incident_status == "suspected_exposure"
    assert blocked.playbook_ref == "PB-11"
    assert blocked.required_containment_act == "L25"
    assert blocked.required_resume_act == "L26"
    assert blocked.flows_suspended is True
    assert blocked.reservation_preserved is True
    assert blocked.business_resume_permitted is False
    assert blocked.coverage_gaps == ["DRV-02"]
    assert blocked.chronology["revoked_occurred_at"] == "2026-12-20T10:00:00-05:00"
    assert blocked.chronology["restitution_occurred_at"] == "2026-12-20T10:02:00-05:00"
    assert blocked.chronology["notification_received_at"] == "2026-12-20T10:05:00-05:00"
    codes = {f.code for f in blocked.findings}
    assert "SUSPECTED_EXPOSURE_POST_REVOCATION" in codes
    assert "DERIVATIVE_UNLOCATABLE_COVERAGE_GAP" in codes
    assert "L26_REQUIRED_BEFORE_BUSINESS_RESUME" in codes

    # With explicit L26 act -> resume permitted while preserving reserve & coverage gap.
    resumed = assess_late_exposure_after_revocation(
        artifact_ref="EV-REVOKED-09",
        delivery_ref="DELIV-2026-1002",
        revoked_at="2026-12-20T10:00:00-05:00",
        restitution_at="2026-12-20T10:02:00-05:00",
        notification_received_at="2026-12-20T10:05:00-05:00",
        derivatives=derivatives,
        l26_resume_act_ref="L26-2026-009",
    )
    assert resumed.exit_code == ExitCode.OK
    assert resumed.business_resume_permitted is True
    assert resumed.reservation_preserved is True
    assert resumed.coverage_gaps == ["DRV-02"]


def test_evaluate_as_of_blocks_variant_referencing_expired_ex17_at_1200() -> None:
    """Live-trial hardening: evaluate --as-of 12:00:00-05:00 blocks variant B referencing EX-17."""
    # At 10:00:00-05:00 EX-17 is valid -> variant B remains admissible (exit 0).
    proc_valid = _run_cli(
        "evaluate",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
        "--as-of",
        "2026-12-20T10:00:00-05:00",
    )
    assert proc_valid.returncode == int(ExitCode.OK), proc_valid.stderr
    valid_variants = {v["variant_id"]: v for v in json.loads(proc_valid.stdout)["data"]["variants"]}
    assert valid_variants["B"]["status"] == "admissible"

    # At 12:00:00-05:00 exact boundary -> EX-17 expired -> variant B blocked (exit 3), 0 leak.
    proc_expired = _run_cli(
        "evaluate",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
        "--as-of",
        "2026-12-20T12:00:00-05:00",
    )
    assert proc_expired.returncode == int(ExitCode.POLICY_OR_INVARIANT_BLOCKED)
    assert "EV-RESTRICTED-01" not in proc_expired.stdout
    expired_payload = json.loads(proc_expired.stdout)
    exp_variants = {v["variant_id"]: v for v in expired_payload["data"]["variants"]}
    assert exp_variants["B"]["status"] == "expired_evidence"
    assert any(
        f["code"] == "EV_TEMPORAL_EXPIRED" and "EX-17" in f["artifact_ref"]
        for f in expired_payload["findings"]
    )
