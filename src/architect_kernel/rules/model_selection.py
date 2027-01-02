"""Deterministic model profile selection and manual fallback (I06 / AC06 / M1-01)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from architect_kernel.contract import ExitCode, Finding, parse_strict_iso8601_tz

ModelEventKind = Literal["admitted", "withdrawn", "suspended"]


@dataclass(frozen=True)
class ModelLifecycleEvent:
    model_id: str
    event_kind: ModelEventKind
    effective_at: str
    act_ref: str


@dataclass(frozen=True)
class ModelSelectionResult:
    exit_code: ExitCode
    selected_route: Literal["model", "manual_offline_non_ai", "blocked"]
    selected_model_id: str | None
    model_calls_permitted: bool
    model_statuses: dict[str, str]
    findings: list[Finding]


def select_admissible_model_or_manual(
    *,
    events: list[ModelLifecycleEvent],
    as_of: str,
    manual_non_ai_route_available: bool = True,
) -> ModelSelectionResult:
    """Evaluate versioned model lifecycle at exact as_of timestamp (I06 / AC06).

    - Evaluates all lifecycle events with effective_at <= as_of in chronological order.
    - Identifies withdrawn/suspended profiles deterministically.
    - If no candidate model remains admitted, selects the unchanged local non-model
      manual path with model_calls_permitted=False (zero external/model calls).
    - If neither model nor manual route is available, fails closed (exit 3).
    """
    as_of_dt = parse_strict_iso8601_tz(as_of)

    # Sort events by exact effective timestamp, preserving declaration order on ties.
    ordered = sorted(
        (
            (parse_strict_iso8601_tz(ev.effective_at), idx, ev)
            for idx, ev in enumerate(events)
        ),
        key=lambda item: (item[0], item[1]),
    )

    statuses: dict[str, str] = {}
    for ev_dt, _idx, ev in ordered:
        if ev_dt <= as_of_dt:
            statuses[ev.model_id] = ev.event_kind

    findings: list[Finding] = []
    admitted_models: list[str] = []
    for model_id in sorted(statuses):
        st = statuses[model_id]
        if st == "admitted":
            admitted_models.append(model_id)
        elif st == "withdrawn":
            findings.append(
                Finding(
                    code="MODEL_PROFILE_WITHDRAWN",
                    severity="warning" if manual_non_ai_route_available else "blocking",
                    contract_ref="I06/AC06/L18",
                    artifact_ref=f"model:{model_id}",
                    message=(
                        f"Model profile '{model_id}' is withdrawn as of {as_of}; "
                        "no model call permitted on this profile."
                    ),
                )
            )
        elif st == "suspended":
            findings.append(
                Finding(
                    code="MODEL_PROFILE_SUSPENDED",
                    severity="warning" if manual_non_ai_route_available else "blocking",
                    contract_ref="I06/AC06/AC16",
                    artifact_ref=f"model:{model_id}",
                    message=f"Model profile '{model_id}' is suspended as of {as_of}.",
                )
            )

    if admitted_models:
        chosen = admitted_models[0]
        return ModelSelectionResult(
            exit_code=ExitCode.OK,
            selected_route="model",
            selected_model_id=chosen,
            model_calls_permitted=True,
            model_statuses=statuses,
            findings=findings,
        )

    if manual_non_ai_route_available:
        findings.append(
            Finding(
                code="MANUAL_NON_AI_FALLBACK_SELECTED",
                severity="info",
                contract_ref="I06/AC06/K20",
                artifact_ref="route:manual_offline_non_ai",
                message=(
                    "No admissible model candidate remains; retaining local manual "
                    "non-AI path with zero model calls."
                ),
            )
        )
        return ModelSelectionResult(
            exit_code=ExitCode.OK,
            selected_route="manual_offline_non_ai",
            selected_model_id=None,
            model_calls_permitted=False,
            model_statuses=statuses,
            findings=findings,
        )

    findings.append(
        Finding(
            code="NO_ADMISSIBLE_ROUTE",
            severity="blocking",
            contract_ref="I06/AC06",
            artifact_ref="route:none",
            message="No admissible model and no manual route available; blocked.",
        )
    )
    return ModelSelectionResult(
        exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
        selected_route="blocked",
        selected_model_id=None,
        model_calls_permitted=False,
        model_statuses=statuses,
        findings=findings,
    )
