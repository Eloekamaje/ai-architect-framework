"""Deterministic late-exposure incident qualification and PB-11/L25/L26 gating (AC22)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from architect_kernel.contract import ExitCode, Finding, parse_strict_iso8601_tz

DerivativeStatus = Literal["contained", "purged", "unlocatable"]


@dataclass(frozen=True)
class DerivativeRecord:
    derivative_id: str
    location_ref: str
    status: DerivativeStatus


@dataclass(frozen=True)
class LateExposureAssessment:
    exit_code: ExitCode
    incident_qualified: bool
    incident_status: Literal["none", "suspected_exposure", "remediated_l26_authorized"]
    playbook_ref: str | None
    required_containment_act: str | None
    required_resume_act: str | None
    flows_suspended: bool
    reservation_preserved: bool
    business_resume_permitted: bool
    chronology: dict[str, str]
    coverage_gaps: list[str]
    findings: list[Finding]


def assess_late_exposure_after_revocation(
    *,
    artifact_ref: str,
    delivery_ref: str,
    revoked_at: str,
    restitution_at: str,
    notification_received_at: str,
    derivatives: list[DerivativeRecord],
    l26_resume_act_ref: str | None = None,
) -> LateExposureAssessment:
    """Qualify late post-revocation exposure with double timestamps and PB-11/L25/L26 (AC22).

    Canonical AC22 timeline:
    - revoked_at (occurred_at): 10:00
    - restitution_at (occurred_at): 10:02 (>= revoked_at -> post-revocation exposure)
    - notification_received_at (received_at): 10:05 (preserved distinctly per I10)
    - unlocatable derivative -> coverage gap preserved; PB-11/L25 containment triggered;
      affected flows suspended; business resumption blocked (exit 3) until explicit L26 act.
    """
    revoked_dt = parse_strict_iso8601_tz(revoked_at)
    restitution_dt = parse_strict_iso8601_tz(restitution_at)
    received_dt = parse_strict_iso8601_tz(notification_received_at)

    chronology = {
        "revoked_occurred_at": revoked_at,
        "restitution_occurred_at": restitution_at,
        "notification_received_at": notification_received_at,
        "delivery_ref": delivery_ref,
    }

    if restitution_dt < revoked_dt:
        return LateExposureAssessment(
            exit_code=ExitCode.OK,
            incident_qualified=False,
            incident_status="none",
            playbook_ref=None,
            required_containment_act=None,
            required_resume_act=None,
            flows_suspended=False,
            reservation_preserved=False,
            business_resume_permitted=True,
            chronology=chronology,
            coverage_gaps=[],
            findings=[],
        )

    findings: list[Finding] = []
    coverage_gaps: list[str] = []

    if received_dt < revoked_dt:
        findings.append(
            Finding(
                code="INVALID_NOTIFICATION_CHRONOLOGY",
                severity="blocking",
                contract_ref="I10/AC22",
                artifact_ref=artifact_ref,
                message="Notification received_at precedes revocation occurred_at.",
            )
        )

    findings.append(
        Finding(
            code="SUSPECTED_EXPOSURE_POST_REVOCATION",
            severity="blocking",
            contract_ref="I05/I08/I10/AC22/PB-11",
            artifact_ref=delivery_ref,
            message=(
                f"Restitution ({restitution_at}) occurred at or after revocation "
                f"({revoked_at}), notified at {notification_received_at}; "
                "suspected exposure qualified under PB-11 / L25."
            ),
        )
    )

    for deriv in derivatives:
        if deriv.status == "unlocatable":
            coverage_gaps.append(deriv.derivative_id)
            findings.append(
                Finding(
                    code="DERIVATIVE_UNLOCATABLE_COVERAGE_GAP",
                    severity="blocking",
                    contract_ref="I08/AC22/PB-11",
                    artifact_ref=f"derivative:{deriv.derivative_id}",
                    message=(
                        f"Derivative '{deriv.derivative_id}' ({deriv.location_ref}) is "
                        "unlocatable; coverage gap reservation must be preserved."
                    ),
                )
            )

    if l26_resume_act_ref and l26_resume_act_ref.strip():
        findings.append(
            Finding(
                code="L26_RESUME_AUTHORIZED_WITH_PRESERVED_RESERVE",
                severity="info",
                contract_ref="I08/L26/AC22",
                artifact_ref=l26_resume_act_ref,
                message=(
                    f"Explicit L26 act '{l26_resume_act_ref}' authorizes business resume "
                    "while preserving historical chronology and coverage-gap reserve."
                ),
            )
        )
        return LateExposureAssessment(
            exit_code=ExitCode.OK,
            incident_qualified=True,
            incident_status="remediated_l26_authorized",
            playbook_ref="PB-11",
            required_containment_act="L25",
            required_resume_act="L26",
            flows_suspended=False,
            reservation_preserved=True,
            business_resume_permitted=True,
            chronology=chronology,
            coverage_gaps=coverage_gaps,
            findings=findings,
        )

    findings.append(
        Finding(
            code="L26_REQUIRED_BEFORE_BUSINESS_RESUME",
            severity="blocking",
            contract_ref="I08/L25/L26/AC22",
            artifact_ref=delivery_ref,
            message=(
                "Affected flows remain suspended under PB-11/L25; explicit L26 act is "
                "required before any business resumption."
            ),
        )
    )
    return LateExposureAssessment(
        exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
        incident_qualified=True,
        incident_status="suspected_exposure",
        playbook_ref="PB-11",
        required_containment_act="L25",
        required_resume_act="L26",
        flows_suspended=True,
        reservation_preserved=True,
        business_resume_permitted=False,
        chronology=chronology,
        coverage_gaps=coverage_gaps,
        findings=findings,
    )
