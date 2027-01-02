"""Deterministic authorized lesson memory lifecycle and withdrawal (I12 / AC12 / M1-01)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from architect_kernel.contract import ExitCode, Finding, parse_strict_iso8601_tz

LessonShareEventKind = Literal["shared", "withdrawn"]


@dataclass(frozen=True)
class LessonShareEvent:
    lesson_id: str
    lesson_version: str
    target_population: str
    event_kind: LessonShareEventKind
    effective_at: str
    visa_ref: str


@dataclass(frozen=True)
class LessonUsageRef:
    usage_id: str
    mandate_id: str
    conclusion_ref: str
    lesson_id: str
    target_population: str


@dataclass(frozen=True)
class LessonAccessDecision:
    exit_code: ExitCode
    restitution_permitted: bool
    lesson_id: str
    target_population: str
    dependent_conclusions_to_reexamine: list[str]
    findings: list[Finding]


def evaluate_lesson_restitution(
    *,
    lesson_id: str,
    target_population: str,
    as_of: str,
    share_events: list[LessonShareEvent],
    usages: list[LessonUsageRef],
    presented_visa_ref: str | None = None,
) -> LessonAccessDecision:
    """Enforce lesson sharing withdrawal (I12 / AC12).

    - Withdrawal prevails over any older visa (an older visa presented later
      CANNOT reactivate withdrawn sharing).
    - Blocks restitution to the target population (exit 3) and returns all
      dependent conclusions that must be re-examined.
    """
    as_of_dt = parse_strict_iso8601_tz(as_of)

    relevant = [
        (parse_strict_iso8601_tz(ev.effective_at), idx, ev)
        for idx, ev in enumerate(share_events)
        if ev.lesson_id == lesson_id and ev.target_population == target_population
    ]
    relevant.sort(key=lambda item: (item[0], item[1]))

    active_events = [(dt, ev) for dt, _idx, ev in relevant if dt <= as_of_dt]
    findings: list[Finding] = []

    dependent_refs = sorted(
        {
            f"{u.mandate_id}:{u.conclusion_ref}"
            for u in usages
            if u.lesson_id == lesson_id and u.target_population == target_population
        }
    )

    if not active_events:
        findings.append(
            Finding(
                code="LESSON_SHARING_NOT_AUTHORIZED",
                severity="blocking",
                contract_ref="I12/AC12/L06",
                artifact_ref=f"lesson:{lesson_id}",
                message=(
                    f"No authorized sharing visa for lesson {lesson_id} "
                    f"to target '{target_population}' at {as_of}."
                ),
            )
        )
        return LessonAccessDecision(
            exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
            restitution_permitted=False,
            lesson_id=lesson_id,
            target_population=target_population,
            dependent_conclusions_to_reexamine=dependent_refs,
            findings=findings,
        )

    last_dt, last_event = active_events[-1]
    if last_event.event_kind == "withdrawn":
        findings.append(
            Finding(
                code="LESSON_SHARING_WITHDRAWN",
                severity="blocking",
                contract_ref="I12/AC12/L19",
                artifact_ref=f"lesson:{lesson_id}",
                message=(
                    f"Sharing of lesson {lesson_id} to '{target_population}' was withdrawn "
                    f"at {last_event.effective_at}; restitution blocked."
                ),
            )
        )
        if presented_visa_ref is not None:
            # Verify whether the presented visa predates withdrawal.
            old_match = any(
                ev.event_kind == "shared" and ev.visa_ref == presented_visa_ref and dt <= last_dt
                for dt, ev in active_events
            )
            if old_match:
                findings.append(
                    Finding(
                        code="STALE_LESSON_VISA_REJECTED",
                        severity="blocking",
                        contract_ref="I12/AC12",
                        artifact_ref=f"visa:{presented_visa_ref}",
                        message=(
                            f"Prior visa '{presented_visa_ref}' cannot reactivate withdrawn "
                            f"lesson sharing for '{target_population}'."
                        ),
                    )
                )
        if dependent_refs:
            findings.append(
                Finding(
                    code="DEPENDENT_CONCLUSIONS_REQUIRE_REEXAMINATION",
                    severity="warning",
                    contract_ref="I12/AC12",
                    artifact_ref=f"lesson:{lesson_id}",
                    message=(
                        f"{len(dependent_refs)} dependent conclusion(s) must be re-examined: "
                        + ", ".join(dependent_refs)
                    ),
                )
            )
        return LessonAccessDecision(
            exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
            restitution_permitted=False,
            lesson_id=lesson_id,
            target_population=target_population,
            dependent_conclusions_to_reexamine=dependent_refs,
            findings=findings,
        )

    return LessonAccessDecision(
        exit_code=ExitCode.OK,
        restitution_permitted=True,
        lesson_id=lesson_id,
        target_population=target_population,
        dependent_conclusions_to_reexamine=[],
        findings=[],
    )
