"""Acceptance tests for AC02, AC07, AC14, and AC21 (MVP-1A · M1-01)."""

from __future__ import annotations

from decimal import Decimal

from architect_kernel.contract import ExitCode
from architect_kernel.rules.capacity import ReturnPayload, WorkLotCapacityEngine


def test_ac02_indivisible_capacity_and_idempotent_repeat_leaves_5_minutes() -> None:
    """AC02 (I02): 20 min available, two indivisible 15 min requests, repeat 1st -> 5 min left."""
    eng = WorkLotCapacityEngine(total_capacity_minutes=20, revision="R1")
    assert eng.propose_lot(lot_id="LOT-1", request_id="REQ-1", owner_actor="arch-1").exit_code == 0
    assert eng.propose_lot(lot_id="LOT-2", request_id="REQ-2", owner_actor="arch-1").exit_code == 0

    # First indivisible 15-min reservation succeeds: 20 - 15 = 5 min available.
    r1 = eng.reserve_capacity(lot_id="LOT-1", request_id="REQ-1", minutes=15)
    assert r1.exit_code == ExitCode.OK
    assert eng.available_capacity == Decimal("5")

    # Second indivisible 15-min request is deferred without debiting capacity.
    r2 = eng.reserve_capacity(lot_id="LOT-2", request_id="REQ-2", minutes=15)
    assert r2.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "INSUFFICIENT_CAPACITY" for f in r2.findings)
    assert eng.available_capacity == Decimal("5")
    assert eng.lots["LOT-2"].status == "proposed"

    # Repeating the first identical request is idempotent -> single debit, 5 min available.
    r1_repeat = eng.reserve_capacity(lot_id="LOT-1", request_id="REQ-1", minutes=15)
    assert r1_repeat.exit_code == ExitCode.OK
    assert r1_repeat.data["idempotent_replay"] is True
    assert r1_repeat.data["reservation_id"] == r1.data["reservation_id"]
    assert eng.available_capacity == Decimal("5")
    assert len(eng.reservations) == 1


def test_ac07_duplicate_return_after_interruption_integrates_once_single_charge() -> None:
    """AC07 (I07): Same return delivered twice after interruption -> 1 finding, 1 charge."""
    eng = WorkLotCapacityEngine(total_capacity_minutes=20, revision="R1")
    eng.propose_lot(lot_id="LOT-1", request_id="REQ-1", owner_actor="arch-1")
    eng.reserve_capacity(lot_id="LOT-1", request_id="REQ-1", minutes=15)
    eng.dispatch_attempt(lot_id="LOT-1", attempt_id="ATT-1", actor_id="spec-1")

    ret = ReturnPayload(
        return_id="RET-001",
        attempt_id="ATT-1",
        lot_id="LOT-1",
        revision="R1",
        actor_id="spec-1",
        consumed_minutes=Decimal("8"),
        summary="Independent security review completed.",
    )
    first = eng.submit_return(ret)
    assert first.exit_code == ExitCode.OK
    assert first.data["integrated_count"] == 1
    assert first.data["consumed_minutes"] == "8"

    # Second identical delivery after interruption -> idempotent, zero double charge.
    second = eng.submit_return(ret)
    assert second.exit_code == ExitCode.OK
    assert second.data["deduplicated"] is True
    assert second.data["integrated_count"] == 1
    assert any(f.code == "DUPLICATE_RETURN_IGNORED" for f in second.findings)
    res_id = eng.lots["LOT-1"].reservation_id
    assert res_id is not None
    assert eng.reservations[res_id].consumed_minutes == Decimal("8")

    # Conflicting duplicate with altered charge must be isolated (never overwritten).
    tampered = ReturnPayload(
        return_id="RET-001",
        attempt_id="ATT-1",
        lot_id="LOT-1",
        revision="R1",
        actor_id="spec-1",
        consumed_minutes=Decimal("12"),
        summary="Altered charge.",
    )
    conflict = eng.submit_return(tampered)
    assert conflict.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "CONFLICTING_RETURN_ISOLATED" for f in conflict.findings)
    assert eng.reservations[res_id].consumed_minutes == Decimal("8")


def test_ac14_confirmed_stop_at_6_of_15_refunds_9_leaving_14_and_defers_15() -> None:
    """AC14 (I02/I07): Stop after 6/15 min out of 20 -> refund 9 -> 14 available, 15 deferred."""
    eng = WorkLotCapacityEngine(total_capacity_minutes=20, revision="R1")
    eng.propose_lot(lot_id="LOT-1", request_id="REQ-1", owner_actor="arch-1")
    eng.propose_lot(lot_id="LOT-2", request_id="REQ-2", owner_actor="arch-1")
    eng.reserve_capacity(lot_id="LOT-1", request_id="REQ-1", minutes=15)
    eng.dispatch_attempt(lot_id="LOT-1", attempt_id="ATT-1", actor_id="spec-1")
    assert eng.available_capacity == Decimal("5")

    # Stop confirmed: TR12/TR16 -> TR17 reconciliation at 6 min -> TR20 refunds 9 min -> 14 min.
    stop_res = eng.suspend_and_stop(lot_id="LOT-1", reason="confirmed_early_stop")
    assert stop_res.exit_code == ExitCode.OK
    assert stop_res.transition_refs == ["TR12", "TR16"]

    # Refund blocked while attempt is still uncertain.
    premature_refund = eng.settle_reservation(lot_id="LOT-1", final_consumed_minutes=6)
    assert premature_refund.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "UNCERTAIN_ATTEMPT_BLOCKS_REFUND" for f in premature_refund.findings)

    rec = eng.reconcile_uncertain_attempt(
        attempt_id="ATT-1",
        termination_proof="HARNESS-STOP-PROOF-001",
        consumed_minutes=6,
    )
    assert rec.exit_code == ExitCode.OK

    settled = eng.settle_reservation(lot_id="LOT-1", final_consumed_minutes=6)
    assert settled.exit_code == ExitCode.OK
    assert settled.data["consumed_minutes"] == "6"
    assert settled.data["refunded_minutes"] == "9"
    assert settled.data["available_minutes"] == "14"
    assert eng.available_capacity == Decimal("14")

    # Second 15-min request remains deferred because 14 < 15.
    r2 = eng.reserve_capacity(lot_id="LOT-2", request_id="REQ-2", minutes=15)
    assert r2.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "INSUFFICIENT_CAPACITY" for f in r2.findings)
    assert eng.available_capacity == Decimal("14")


def test_ac21_cancel_reserved_lot_before_start_and_reject_stale_order() -> None:
    """AC21 (I02/I07): TR12 -> TR20 (non-start proof) -> TR22; stale start order rejected."""
    eng = WorkLotCapacityEngine(total_capacity_minutes=20, revision="R1")
    eng.propose_lot(lot_id="LOT-1", request_id="REQ-1", owner_actor="arch-1")
    eng.reserve_capacity(lot_id="LOT-1", request_id="REQ-1", minutes=15)
    assert eng.available_capacity == Decimal("5")

    # TR20 cannot run directly while lot is still 'reserved' (requires TR12 first).
    direct_settle = eng.settle_reservation(
        lot_id="LOT-1", final_consumed_minutes=0, non_start_proof="PROOF-NO-START"
    )
    assert direct_settle.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "TR12_REQUIRED_BEFORE_TR20" for f in direct_settle.findings)

    # TR12 suspends the reserved lot (no active attempt -> no TR16).
    susp = eng.suspend_and_stop(lot_id="LOT-1", reason="cancelled_before_start")
    assert susp.exit_code == ExitCode.OK
    assert susp.transition_refs == ["TR12"]

    # TR20 without proof of non-start must fail closed.
    no_proof = eng.settle_reservation(lot_id="LOT-1", final_consumed_minutes=0)
    assert no_proof.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "NON_START_PROOF_REQUIRED" for f in no_proof.findings)

    # TR20 with proof of non-start refunds full 15 min -> 20 min available.
    settled = eng.settle_reservation(
        lot_id="LOT-1", final_consumed_minutes=0, non_start_proof="NON-START-ATTESTATION-42"
    )
    assert settled.exit_code == ExitCode.OK
    assert eng.available_capacity == Decimal("20")

    # TR22 closes the lot cleanly.
    closed = eng.abandon_lot(
        lot_id="LOT-1", reason="cancelled_prior_to_start", gap_owner="synthetic-owner"
    )
    assert closed.exit_code == ExitCode.OK
    assert closed.transition_refs == ["TR22"]
    assert eng.lots["LOT-1"].status == "closed"

    # Presenting a stale start order afterwards -> rejected, 0 attempt, 0 residual debit.
    stale_order = eng.dispatch_attempt(
        lot_id="LOT-1", attempt_id="ATT-STALE", actor_id="spec-1", order_revision="R1"
    )
    assert stale_order.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "STALE_ORDER_REJECTED" for f in stale_order.findings)
    assert len(eng.attempts) == 0
    assert eng.available_capacity == Decimal("20")
