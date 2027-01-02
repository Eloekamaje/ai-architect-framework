"""Deterministic work-lot, attempt, and capacity state machine (M1-01).

Implements v0.68 contracts I02, I07, I11 and transitions TR07-TR22 covering:
- AC02: Indivisible capacity reservations + idempotent repeat request (20 -> 15 -> 5).
- AC07: Duplicate return delivery deduplication + single consumption charge.
- AC11: Late return arriving after handover with reduced rights (isolated, no auto-relaunch).
- AC14: Confirmed stop after partial consumption (6/15 -> refund 9 -> 14 available, 15 deferred).
- AC19: Out-of-scope source requested during active lot (TR12/TR16, zero anticipatory read,
        reconcile TR17/TR20 before TR13 with new admitted source and distinct request).
- AC21: Pre-start cancellation (TR12 -> TR20 with non-start proof -> TR22) + stale order rejected.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Literal

from architect_kernel.contract import ExitCode, Finding

LotStatus = Literal["proposed", "reserved", "in_progress", "received", "suspended", "closed"]
AttemptStatus = Literal["in_progress", "uncertain", "terminated"]
ReservationStatus = Literal["engaged", "settled"]


@dataclass
class CapacityReservation:
    reservation_id: str
    request_id: str
    lot_id: str
    reserved_minutes: Decimal
    consumed_minutes: Decimal = Decimal("0")
    status: ReservationStatus = "engaged"


@dataclass
class AttemptRecord:
    attempt_id: str
    lot_id: str
    revision: str
    actor_id: str
    status: AttemptStatus = "in_progress"
    consumed_minutes: Decimal = Decimal("0")
    termination_proof: str | None = None


@dataclass
class ReturnPayload:
    return_id: str
    attempt_id: str
    lot_id: str
    revision: str
    actor_id: str
    consumed_minutes: Decimal
    summary: str


@dataclass
class WorkLot:
    lot_id: str
    request_id: str
    revision: str
    owner_actor: str
    allowed_sources: set[str]
    status: LotStatus = "proposed"
    reservation_id: str | None = None
    active_attempt_id: str | None = None
    integrated_returns: dict[str, ReturnPayload] = field(default_factory=dict)
    isolated_returns: list[tuple[ReturnPayload, str]] = field(default_factory=list)
    closure_reason: str | None = None


@dataclass
class TransitionOutcome:
    exit_code: ExitCode
    transition_refs: list[str]
    findings: list[Finding]
    data: dict[str, object]


class WorkLotCapacityEngine:
    """In-memory deterministic state machine enforcing TR07-TR22, I02, I07, and I11."""

    def __init__(self, total_capacity_minutes: Decimal | int | str, revision: str = "R1") -> None:
        self.total_capacity = Decimal(str(total_capacity_minutes))
        self.available_capacity = self.total_capacity
        self.current_revision = revision
        self.active_owner_rights: set[str] = set()
        self.handover_epoch: int = 0
        self.lots: dict[str, WorkLot] = {}
        self.reservations: dict[str, CapacityReservation] = {}
        self.reservations_by_key: dict[tuple[str, str], str] = {}
        self.attempts: dict[str, AttemptRecord] = {}
        self.lot_handover_epoch: dict[str, int] = {}

    def propose_lot(
        self,
        *,
        lot_id: str,
        request_id: str,
        owner_actor: str,
        allowed_sources: set[str] | None = None,
    ) -> TransitionOutcome:
        """TR07: Propose a new work lot on the current mandate revision."""
        if lot_id in self.lots:
            return TransitionOutcome(
                exit_code=ExitCode.CONCURRENCY_CONFLICT,
                transition_refs=["TR07"],
                findings=[
                    Finding(
                        code="LOT_ALREADY_EXISTS",
                        severity="blocking",
                        contract_ref="I01/TR07",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Work lot {lot_id} already exists.",
                    )
                ],
                data={"lot_id": lot_id},
            )
        lot = WorkLot(
            lot_id=lot_id,
            request_id=request_id,
            revision=self.current_revision,
            owner_actor=owner_actor,
            allowed_sources=set(allowed_sources or set()),
        )
        self.lots[lot_id] = lot
        self.lot_handover_epoch[lot_id] = self.handover_epoch
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR07"],
            findings=[],
            data={"lot_id": lot_id, "status": lot.status, "revision": lot.revision},
        )

    def reserve_capacity(
        self,
        *,
        lot_id: str,
        request_id: str,
        minutes: Decimal | int | str,
        l16_authorized: bool = True,
    ) -> TransitionOutcome:
        """TR08 + TR18 (AC02, I02): Indivisible capacity reservation with idempotency."""
        req_minutes = Decimal(str(minutes))
        if req_minutes <= Decimal("0"):
            return TransitionOutcome(
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                transition_refs=["TR08", "TR18"],
                findings=[
                    Finding(
                        code="INVALID_CAPACITY_AMOUNT",
                        severity="blocking",
                        contract_ref="I02/TR18",
                        artifact_ref=f"lot:{lot_id}",
                        message="Requested capacity must be strictly positive.",
                    )
                ],
                data={"available_minutes": str(self.available_capacity)},
            )

        if not l16_authorized:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR18"],
                findings=[
                    Finding(
                        code="L16_AUTHORIZATION_REQUIRED",
                        severity="blocking",
                        contract_ref="I02/L16/TR18",
                        artifact_ref=f"lot:{lot_id}",
                        message="Capacity reservation requires L16 authorization.",
                    )
                ],
                data={"available_minutes": str(self.available_capacity)},
            )

        # Idempotent repeat of an identical (request_id, lot_id) returns the existing engagement.
        existing_res_id = self.reservations_by_key.get((request_id, lot_id))
        if existing_res_id is not None:
            existing = self.reservations[existing_res_id]
            return TransitionOutcome(
                exit_code=ExitCode.OK,
                transition_refs=["TR08", "TR18"],
                findings=[
                    Finding(
                        code="IDEMPOTENT_RESERVATION_REPLAY",
                        severity="info",
                        contract_ref="I02/AC02",
                        artifact_ref=f"reservation:{existing.reservation_id}",
                        message="Repeated identical reservation returned existing engagement.",
                    )
                ],
                data={
                    "reservation_id": existing.reservation_id,
                    "reserved_minutes": str(existing.reserved_minutes),
                    "available_minutes": str(self.available_capacity),
                    "idempotent_replay": True,
                },
            )

        lot = self.lots.get(lot_id)
        if lot is None or lot.status != "proposed":
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR08"],
                findings=[
                    Finding(
                        code="LOT_NOT_PROPOSED",
                        severity="blocking",
                        contract_ref="I02/TR08",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Lot {lot_id} must be in 'proposed' state before reservation.",
                    )
                ],
                data={"available_minutes": str(self.available_capacity)},
            )

        if self.available_capacity < req_minutes:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR08", "TR18"],
                findings=[
                    Finding(
                        code="INSUFFICIENT_CAPACITY",
                        severity="blocking",
                        contract_ref="I02/AC02/AC14",
                        artifact_ref=f"lot:{lot_id}",
                        message=(
                            f"Indivisible request of {req_minutes} min exceeds "
                            f"available balance {self.available_capacity} min; deferred."
                        ),
                    )
                ],
                data={
                    "deferred": True,
                    "requested_minutes": str(req_minutes),
                    "available_minutes": str(self.available_capacity),
                },
            )

        res_id = f"RES-{len(self.reservations) + 1:03d}"
        res = CapacityReservation(
            reservation_id=res_id,
            request_id=request_id,
            lot_id=lot_id,
            reserved_minutes=req_minutes,
        )
        self.reservations[res_id] = res
        self.reservations_by_key[(request_id, lot_id)] = res_id
        self.available_capacity -= req_minutes
        lot.reservation_id = res_id
        lot.status = "reserved"
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR08", "TR18"],
            findings=[],
            data={
                "reservation_id": res_id,
                "reserved_minutes": str(req_minutes),
                "available_minutes": str(self.available_capacity),
                "idempotent_replay": False,
            },
        )

    def dispatch_attempt(
        self,
        *,
        lot_id: str,
        attempt_id: str,
        actor_id: str,
        order_revision: str | None = None,
    ) -> TransitionOutcome:
        """TR09 + TR14 (AC21): Dispatch an execution order for a reserved lot."""
        lot = self.lots.get(lot_id)
        if lot is None:
            return TransitionOutcome(
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                transition_refs=["TR09"],
                findings=[
                    Finding(
                        code="LOT_NOT_FOUND",
                        severity="blocking",
                        contract_ref="I05/TR09",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Unknown work lot: {lot_id}",
                    )
                ],
                data={},
            )

        if lot.status != "reserved":
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR09", "TR14"],
                findings=[
                    Finding(
                        code="STALE_ORDER_REJECTED",
                        severity="blocking",
                        contract_ref="I02/I07/AC21/TR14",
                        artifact_ref=f"lot:{lot_id}",
                        message=(
                            f"Refused start order for lot {lot_id} in state '{lot.status}'; "
                            "no attempt created and zero residual debit."
                        ),
                    )
                ],
                data={
                    "lot_status": lot.status,
                    "attempts_count": len(self.attempts),
                    "available_minutes": str(self.available_capacity),
                },
            )

        if order_revision is not None and order_revision != self.current_revision:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR09"],
                findings=[
                    Finding(
                        code="ORDER_REVISION_MISMATCH",
                        severity="blocking",
                        contract_ref="I05/TR09",
                        artifact_ref=f"lot:{lot_id}",
                        message=(
                            f"Order revision '{order_revision}' does not match "
                            f"current revision '{self.current_revision}'."
                        ),
                    )
                ],
                data={},
            )

        if lot.active_attempt_id is not None:
            prev = self.attempts[lot.active_attempt_id]
            if prev.status in {"in_progress", "uncertain"}:
                return TransitionOutcome(
                    exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                    transition_refs=["TR14"],
                    findings=[
                        Finding(
                            code="CONCURRENT_ATTEMPT_BLOCKED",
                            severity="blocking",
                            contract_ref="I07/TR14",
                            artifact_ref=f"attempt:{prev.attempt_id}",
                            message=f"Lot {lot_id} already has active/uncertain attempt.",
                        )
                    ],
                    data={},
                )

        if lot.reservation_id is None or self.reservations[lot.reservation_id].status != "engaged":
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR09"],
                findings=[
                    Finding(
                        code="RESERVATION_NOT_ENGAGED",
                        severity="blocking",
                        contract_ref="I02/TR09",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Lot {lot_id} has no engaged capacity reservation.",
                    )
                ],
                data={},
            )

        attempt = AttemptRecord(
            attempt_id=attempt_id,
            lot_id=lot_id,
            revision=self.current_revision,
            actor_id=actor_id,
            status="in_progress",
        )
        self.attempts[attempt_id] = attempt
        lot.active_attempt_id = attempt_id
        lot.status = "in_progress"
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR09", "TR14"],
            findings=[],
            data={"lot_id": lot_id, "attempt_id": attempt_id, "status": lot.status},
        )

    def submit_return(self, payload: ReturnPayload) -> TransitionOutcome:
        """TR10 + TR15 + TR19 (AC07, AC11): Integrate, deduplicate, or isolate a return."""
        lot = self.lots.get(payload.lot_id)
        attempt = self.attempts.get(payload.attempt_id)
        if lot is None or attempt is None or attempt.lot_id != payload.lot_id:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR10", "TR15"],
                findings=[
                    Finding(
                        code="UNKNOWN_LOT_OR_ATTEMPT",
                        severity="blocking",
                        contract_ref="I07/TR15",
                        artifact_ref=f"return:{payload.return_id}",
                        message="Return does not match a known lot/attempt pair.",
                    )
                ],
                data={},
            )

        # AC07: Idempotent duplicate delivery of an already integrated return.
        existing = lot.integrated_returns.get(payload.return_id)
        if existing is not None:
            if (
                existing.attempt_id == payload.attempt_id
                and existing.revision == payload.revision
                and existing.actor_id == payload.actor_id
                and existing.consumed_minutes == payload.consumed_minutes
            ):
                return TransitionOutcome(
                    exit_code=ExitCode.OK,
                    transition_refs=["TR10", "TR15"],
                    findings=[
                        Finding(
                            code="DUPLICATE_RETURN_IGNORED",
                            severity="info",
                            contract_ref="I07/AC07",
                            artifact_ref=f"return:{payload.return_id}",
                            message=(
                                f"Duplicate return {payload.return_id} for attempt "
                                f"{payload.attempt_id} ignored; single charge preserved."
                            ),
                        )
                    ],
                    data={
                        "integrated_count": len(lot.integrated_returns),
                        "consumed_minutes": str(attempt.consumed_minutes),
                        "deduplicated": True,
                    },
                )
            lot.isolated_returns.append((payload, "conflicting_duplicate_return"))
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR15"],
                findings=[
                    Finding(
                        code="CONFLICTING_RETURN_ISOLATED",
                        severity="blocking",
                        contract_ref="I07/AC07/TR15",
                        artifact_ref=f"return:{payload.return_id}",
                        message="Conflicting return metadata/charge isolated for reconciliation.",
                    )
                ],
                data={"isolated_count": len(lot.isolated_returns)},
            )

        # AC11: Return arriving after a handover with reduced rights MUST be isolated.
        if self.lot_handover_epoch.get(lot.lot_id, 0) < self.handover_epoch:
            lot.isolated_returns.append((payload, "late_return_after_handover_reduced_rights"))
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR10", "TR21"],
                findings=[
                    Finding(
                        code="LATE_RETURN_AFTER_HANDOVER_ISOLATED",
                        severity="blocking",
                        contract_ref="I11/I07/AC11/TR21",
                        artifact_ref=f"return:{payload.return_id}",
                        message=(
                            "Prior return arrived after handover under reduced rights; "
                            "isolated with zero automatic relaunch."
                        ),
                    )
                ],
                data={
                    "lot_status": lot.status,
                    "auto_relaunch_triggered": False,
                    "isolated_count": len(lot.isolated_returns),
                    "integrated_count": len(lot.integrated_returns),
                },
            )

        if lot.status != "in_progress" or attempt.status != "in_progress":
            reason = f"unexpected_state:{lot.status}/{attempt.status}"
            lot.isolated_returns.append((payload, reason))
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR10", "TR15"],
                findings=[
                    Finding(
                        code="RETURN_ISOLATED_NON_ACTIVE_LOT",
                        severity="blocking",
                        contract_ref="I07/TR10",
                        artifact_ref=f"return:{payload.return_id}",
                        message=f"Return isolated because lot state is '{lot.status}'.",
                    )
                ],
                data={"isolated_count": len(lot.isolated_returns)},
            )

        if payload.revision != attempt.revision or payload.actor_id != attempt.actor_id:
            lot.isolated_returns.append((payload, "origin_or_revision_mismatch"))
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR15"],
                findings=[
                    Finding(
                        code="RETURN_ORIGIN_OR_REVISION_MISMATCH",
                        severity="blocking",
                        contract_ref="I07/TR15",
                        artifact_ref=f"return:{payload.return_id}",
                        message="Return origin or revision does not match active attempt.",
                    )
                ],
                data={"isolated_count": len(lot.isolated_returns)},
            )

        # Integrate return once and charge consumption once (TR10 + TR15 + TR19).
        attempt.consumed_minutes = payload.consumed_minutes
        attempt.status = "terminated"
        lot.integrated_returns[payload.return_id] = payload
        lot.status = "received"
        if lot.reservation_id is not None:
            self.reservations[lot.reservation_id].consumed_minutes = payload.consumed_minutes
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR10", "TR15", "TR19"],
            findings=[],
            data={
                "integrated_count": len(lot.integrated_returns),
                "consumed_minutes": str(attempt.consumed_minutes),
                "lot_status": lot.status,
                "deduplicated": False,
            },
        )

    def perform_handover(
        self, *, new_owner_actor: str, reduced_rights: set[str]
    ) -> TransitionOutcome:
        """TR03 + TR04 + TR12 (AC11, I11): Transfer ownership and suspend active lots."""
        self.handover_epoch += 1
        self.active_owner_rights = set(reduced_rights)
        suspended_lots: list[str] = []
        for lot in self.lots.values():
            if lot.status in {"proposed", "reserved", "in_progress", "received"}:
                lot.status = "suspended"
                suspended_lots.append(lot.lot_id)
                if lot.active_attempt_id is not None:
                    att = self.attempts[lot.active_attempt_id]
                    if att.status == "in_progress":
                        att.status = "uncertain"
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR03", "TR04", "TR12"],
            findings=[],
            data={
                "new_owner_actor": new_owner_actor,
                "handover_epoch": self.handover_epoch,
                "suspended_lots": suspended_lots,
            },
        )

    def request_out_of_scope_source(self, *, lot_id: str, source_ref: str) -> TransitionOutcome:
        """TR12 + TR16 (AC19, I03/I04/I07): Suspend lot & mark attempt uncertain; zero read."""
        lot = self.lots.get(lot_id)
        if lot is None:
            return TransitionOutcome(
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                transition_refs=["TR12"],
                findings=[
                    Finding(
                        code="LOT_NOT_FOUND",
                        severity="blocking",
                        contract_ref="I03/AC19",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Unknown work lot: {lot_id}",
                    )
                ],
                data={},
            )
        if source_ref in lot.allowed_sources:
            return TransitionOutcome(
                exit_code=ExitCode.OK,
                transition_refs=[],
                findings=[],
                data={"source_ref": source_ref, "read_permitted": True},
            )

        transitions = ["TR12"]
        lot.status = "suspended"
        if lot.active_attempt_id is not None:
            att = self.attempts[lot.active_attempt_id]
            if att.status == "in_progress":
                att.status = "uncertain"
                transitions.append("TR16")
        return TransitionOutcome(
            exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
            transition_refs=transitions,
            findings=[
                Finding(
                    code="OUT_OF_SCOPE_SOURCE_BLOCKED",
                    severity="blocking",
                    contract_ref="I03/I04/I07/AC19",
                    artifact_ref=f"source:{source_ref}",
                    message=(
                        f"Source '{source_ref}' is outside lot {lot_id} scope; "
                        "zero anticipatory read permitted, lot suspended (TR12/TR16)."
                    ),
                )
            ],
            data={
                "lot_status": lot.status,
                "attempt_status": (
                    self.attempts[lot.active_attempt_id].status
                    if lot.active_attempt_id
                    else None
                ),
                "anticipatory_read_performed": False,
            },
        )

    def suspend_and_stop(self, *, lot_id: str, reason: str) -> TransitionOutcome:
        """TR12 (+ TR16 if active attempt) for confirmed stop (AC14) or pre-start cancel (AC21)."""
        lot = self.lots.get(lot_id)
        if lot is None:
            return TransitionOutcome(
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                transition_refs=["TR12"],
                findings=[
                    Finding(
                        code="LOT_NOT_FOUND",
                        severity="blocking",
                        contract_ref="I02/TR12",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Unknown work lot: {lot_id}",
                    )
                ],
                data={},
            )
        transitions = ["TR12"]
        lot.status = "suspended"
        if lot.active_attempt_id is not None:
            att = self.attempts[lot.active_attempt_id]
            if att.status == "in_progress":
                att.status = "uncertain"
                transitions.append("TR16")
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=transitions,
            findings=[],
            data={"lot_id": lot_id, "lot_status": lot.status, "reason": reason},
        )

    def reconcile_uncertain_attempt(
        self,
        *,
        attempt_id: str,
        termination_proof: str,
        consumed_minutes: Decimal | int | str,
    ) -> TransitionOutcome:
        """TR17 (AC14, AC19): Reconcile an uncertain attempt to terminated with proof."""
        att = self.attempts.get(attempt_id)
        if att is None or att.status != "uncertain":
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR17"],
                findings=[
                    Finding(
                        code="ATTEMPT_NOT_UNCERTAIN",
                        severity="blocking",
                        contract_ref="I07/TR17",
                        artifact_ref=f"attempt:{attempt_id}",
                        message=f"Attempt {attempt_id} is not in 'uncertain' state.",
                    )
                ],
                data={},
            )
        if not termination_proof.strip():
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR17"],
                findings=[
                    Finding(
                        code="TERMINATION_PROOF_REQUIRED",
                        severity="blocking",
                        contract_ref="I07/TR17",
                        artifact_ref=f"attempt:{attempt_id}",
                        message="Reconciliation TR17 requires an explicit termination proof.",
                    )
                ],
                data={},
            )
        att.consumed_minutes = Decimal(str(consumed_minutes))
        att.termination_proof = termination_proof
        att.status = "terminated"
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR17"],
            findings=[],
            data={
                "attempt_id": attempt_id,
                "status": att.status,
                "consumed_minutes": str(att.consumed_minutes),
            },
        )

    def settle_reservation(
        self,
        *,
        lot_id: str,
        final_consumed_minutes: Decimal | int | str,
        non_start_proof: str | None = None,
    ) -> TransitionOutcome:
        """TR20 (AC14, AC19, AC21): Settle engaged reservation and refund exact unused remainder."""
        lot = self.lots.get(lot_id)
        if lot is None or lot.reservation_id is None:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR20"],
                findings=[
                    Finding(
                        code="NO_RESERVATION_TO_SETTLE",
                        severity="blocking",
                        contract_ref="I02/TR20",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Lot {lot_id} has no reservation to settle.",
                    )
                ],
                data={},
            )
        res = self.reservations[lot.reservation_id]
        if res.status == "settled":
            return TransitionOutcome(
                exit_code=ExitCode.OK,
                transition_refs=["TR20"],
                findings=[],
                data={
                    "reservation_id": res.reservation_id,
                    "already_settled": True,
                    "available_minutes": str(self.available_capacity),
                },
            )

        # TR20 guard: lot must NOT remain in 'reserved' state when settling (requires TR12 first).
        if lot.status == "reserved":
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR20"],
                findings=[
                    Finding(
                        code="TR12_REQUIRED_BEFORE_TR20",
                        severity="blocking",
                        contract_ref="I02/AC21/TR20",
                        artifact_ref=f"lot:{lot_id}",
                        message="Lot must be suspended via TR12 before settling reservation.",
                    )
                ],
                data={"available_minutes": str(self.available_capacity)},
            )

        # TR20 guard: either active attempt is terminated OR non-start proof is supplied.
        if lot.active_attempt_id is not None:
            att = self.attempts[lot.active_attempt_id]
            if att.status != "terminated":
                return TransitionOutcome(
                    exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                    transition_refs=["TR20"],
                    findings=[
                        Finding(
                            code="UNCERTAIN_ATTEMPT_BLOCKS_REFUND",
                            severity="blocking",
                            contract_ref="I02/I07/TR20",
                            artifact_ref=f"attempt:{att.attempt_id}",
                            message="Cannot release capacity while attempt is not terminated.",
                        )
                    ],
                    data={"available_minutes": str(self.available_capacity)},
                )
        elif not (non_start_proof and non_start_proof.strip()):
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR20"],
                findings=[
                    Finding(
                        code="NON_START_PROOF_REQUIRED",
                        severity="blocking",
                        contract_ref="I02/AC21/TR20",
                        artifact_ref=f"lot:{lot_id}",
                        message="Pre-start settlement TR20 requires explicit proof of non-start.",
                    )
                ],
                data={"available_minutes": str(self.available_capacity)},
            )

        consumed = Decimal(str(final_consumed_minutes))
        if consumed < Decimal("0") or consumed > res.reserved_minutes:
            return TransitionOutcome(
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                transition_refs=["TR20"],
                findings=[
                    Finding(
                        code="INVALID_CONSUMED_MINUTES",
                        severity="blocking",
                        contract_ref="I02/TR20",
                        artifact_ref=f"reservation:{res.reservation_id}",
                        message=(
                            f"Consumed {consumed} min out of bounds [0, {res.reserved_minutes}]."
                        ),
                    )
                ],
                data={},
            )

        refund = res.reserved_minutes - consumed
        res.consumed_minutes = consumed
        res.status = "settled"
        self.available_capacity += refund
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR20"],
            findings=[],
            data={
                "reservation_id": res.reservation_id,
                "consumed_minutes": str(consumed),
                "refunded_minutes": str(refund),
                "available_minutes": str(self.available_capacity),
            },
        )

    def reopen_suspended_lot(
        self,
        *,
        lot_id: str,
        new_request_id: str,
        admitted_sources: set[str],
        l02_admitted: bool,
    ) -> TransitionOutcome:
        """TR13 (AC19): Re-propose suspended lot ONLY after TR17 + TR20 + new request + L02."""
        lot = self.lots.get(lot_id)
        if lot is None or lot.status != "suspended":
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR13"],
                findings=[
                    Finding(
                        code="LOT_NOT_SUSPENDED",
                        severity="blocking",
                        contract_ref="I07/TR13",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Lot {lot_id} must be suspended before TR13.",
                    )
                ],
                data={},
            )

        if lot.active_attempt_id is not None:
            att = self.attempts[lot.active_attempt_id]
            if att.status != "terminated":
                return TransitionOutcome(
                    exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                    transition_refs=["TR13"],
                    findings=[
                        Finding(
                            code="TR17_REQUIRED_BEFORE_TR13",
                            severity="blocking",
                            contract_ref="I07/AC19/TR13",
                            artifact_ref=f"attempt:{att.attempt_id}",
                            message="Prior attempt must be reconciled via TR17 before TR13.",
                        )
                    ],
                    data={},
                )

        if (
            lot.reservation_id is not None
            and self.reservations[lot.reservation_id].status != "settled"
        ):
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR13"],
                findings=[
                    Finding(
                        code="TR20_REQUIRED_BEFORE_TR13",
                        severity="blocking",
                        contract_ref="I02/AC19/TR13",
                        artifact_ref=f"reservation:{lot.reservation_id}",
                        message="Prior reservation must be settled via TR20 before TR13.",
                    )
                ],
                data={},
            )

        if new_request_id == lot.request_id:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR13"],
                findings=[
                    Finding(
                        code="DISTINCT_REQUEST_ID_REQUIRED",
                        severity="blocking",
                        contract_ref="I07/AC19/TR13",
                        artifact_ref=f"lot:{lot_id}",
                        message="TR13 requires a distinct new request_id after scope change.",
                    )
                ],
                data={},
            )

        if not l02_admitted:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR13"],
                findings=[
                    Finding(
                        code="L02_SOURCE_ADMISSION_REQUIRED",
                        severity="blocking",
                        contract_ref="I03/AC19/TR13",
                        artifact_ref=f"lot:{lot_id}",
                        message="New source requires prior L02 admission before TR13.",
                    )
                ],
                data={},
            )

        lot.request_id = new_request_id
        lot.allowed_sources |= set(admitted_sources)
        lot.reservation_id = None
        lot.active_attempt_id = None
        lot.status = "proposed"
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR13"],
            findings=[],
            data={
                "lot_id": lot_id,
                "status": lot.status,
                "new_request_id": new_request_id,
                "allowed_sources": sorted(lot.allowed_sources),
            },
        )

    def abandon_lot(self, *, lot_id: str, reason: str, gap_owner: str) -> TransitionOutcome:
        """TR22 (AC21): Close a proposed or suspended lot after all reservations are settled."""
        lot = self.lots.get(lot_id)
        if lot is None or lot.status not in {"proposed", "suspended"}:
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR22"],
                findings=[
                    Finding(
                        code="LOT_CANNOT_BE_ABANDONED",
                        severity="blocking",
                        contract_ref="I07/TR22",
                        artifact_ref=f"lot:{lot_id}",
                        message=f"Lot {lot_id} cannot be abandoned from current state.",
                    )
                ],
                data={},
            )
        if lot.active_attempt_id is not None:
            att = self.attempts[lot.active_attempt_id]
            if att.status != "terminated":
                return TransitionOutcome(
                    exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                    transition_refs=["TR22"],
                    findings=[
                        Finding(
                            code="PENDING_ATTEMPT_BLOCKS_TR22",
                            severity="blocking",
                            contract_ref="I07/TR22",
                            artifact_ref=f"attempt:{att.attempt_id}",
                            message="Cannot close lot with non-terminated attempt.",
                        )
                    ],
                    data={},
                )
        if (
            lot.reservation_id is not None
            and self.reservations[lot.reservation_id].status != "settled"
        ):
            return TransitionOutcome(
                exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
                transition_refs=["TR22"],
                findings=[
                    Finding(
                        code="UNSETTLED_RESERVATION_BLOCKS_TR22",
                        severity="blocking",
                        contract_ref="I02/TR22",
                        artifact_ref=f"reservation:{lot.reservation_id}",
                        message="Reservation must be settled via TR20 before TR22 closure.",
                    )
                ],
                data={},
            )
        lot.status = "closed"
        lot.closure_reason = f"{reason} (gap_owner={gap_owner})"
        return TransitionOutcome(
            exit_code=ExitCode.OK,
            transition_refs=["TR22"],
            findings=[],
            data={
                "lot_id": lot_id,
                "status": lot.status,
                "closure_reason": lot.closure_reason,
                "available_minutes": str(self.available_capacity),
            },
        )
