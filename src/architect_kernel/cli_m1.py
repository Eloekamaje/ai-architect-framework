"""CLI wrappers for MVP-1A deterministic rules and EDD engine (AC06, AC12, AC22, M1-03)."""

from __future__ import annotations

import pathlib
from typing import Any

import yaml

from architect_kernel.contract import CliResponse, ExitCode, Finding
from architect_kernel.edd.metrics import (
    EddRunMetadata,
    EddTrialRecord,
    grade_edd_run,
    load_edd_scenarios,
)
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


def _load_structured(path: pathlib.Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _usage_error(command: str, artifact_ref: str, msg: str) -> CliResponse:
    return CliResponse(
        command=command,
        exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
        data={},
        findings=[
            Finding(
                code="CLI_INPUT_ERROR",
                severity="blocking",
                contract_ref="ADR-007/M1",
                artifact_ref=artifact_ref,
                message=msg,
            )
        ],
    )


def run_check_model(
    events_path: pathlib.Path,
    *,
    as_of: str,
    manual_non_ai_route_available: bool = True,
) -> CliResponse:
    """CLI handler for `architect-kernel check-model` (I06 / AC06)."""
    if not events_path.is_file():
        return _usage_error(
            "check-model", str(events_path), f"Events file not found: {events_path}"
        )
    try:
        raw = _load_structured(events_path)
        items = raw.get("events", raw) if isinstance(raw, dict) else raw
        if not isinstance(items, list):
            raise ValueError("Expected a list of model lifecycle events.")
        events = [
            ModelLifecycleEvent(
                model_id=str(it["model_id"]),
                event_kind=it["event_kind"],
                effective_at=str(it["effective_at"]),
                act_ref=str(it.get("act_ref", "")),
            )
            for it in items
        ]
        res = select_admissible_model_or_manual(
            events=events,
            as_of=as_of,
            manual_non_ai_route_available=manual_non_ai_route_available,
        )
    except (ValueError, KeyError, TypeError) as exc:
        return _usage_error("check-model", str(events_path), str(exc))

    return CliResponse(
        command="check-model",
        exit_code=res.exit_code,
        data={
            "as_of": as_of,
            "selected_route": res.selected_route,
            "selected_model_id": res.selected_model_id,
            "model_calls_permitted": res.model_calls_permitted,
            "model_statuses": res.model_statuses,
        },
        findings=res.findings,
    )


def run_check_lesson(
    registry_path: pathlib.Path,
    *,
    lesson_id: str,
    target_population: str,
    as_of: str,
    presented_visa_ref: str | None = None,
) -> CliResponse:
    """CLI handler for `architect-kernel check-lesson` (I12 / AC12)."""
    if not registry_path.is_file():
        return _usage_error(
            "check-lesson", str(registry_path), f"Registry file not found: {registry_path}"
        )
    try:
        raw = _load_structured(registry_path)
        if not isinstance(raw, dict):
            raise ValueError("Registry must be a mapping with share_events and usages.")
        share_events = [
            LessonShareEvent(
                lesson_id=str(ev["lesson_id"]),
                lesson_version=str(ev.get("lesson_version", "1.0")),
                target_population=str(ev["target_population"]),
                event_kind=ev["event_kind"],
                effective_at=str(ev["effective_at"]),
                visa_ref=str(ev.get("visa_ref", "")),
            )
            for ev in raw.get("share_events", [])
        ]
        usages = [
            LessonUsageRef(
                usage_id=str(u["usage_id"]),
                mandate_id=str(u["mandate_id"]),
                conclusion_ref=str(u["conclusion_ref"]),
                lesson_id=str(u["lesson_id"]),
                target_population=str(u["target_population"]),
            )
            for u in raw.get("usages", [])
        ]
        res = evaluate_lesson_restitution(
            lesson_id=lesson_id,
            target_population=target_population,
            as_of=as_of,
            share_events=share_events,
            usages=usages,
            presented_visa_ref=presented_visa_ref,
        )
    except (ValueError, KeyError, TypeError) as exc:
        return _usage_error("check-lesson", str(registry_path), str(exc))

    return CliResponse(
        command="check-lesson",
        exit_code=res.exit_code,
        data={
            "lesson_id": res.lesson_id,
            "target_population": res.target_population,
            "restitution_permitted": res.restitution_permitted,
            "dependent_conclusions_to_reexamine": res.dependent_conclusions_to_reexamine,
        },
        findings=res.findings,
    )


def run_assess_exposure(
    incident_path: pathlib.Path,
    *,
    l26_resume_act_ref: str | None = None,
) -> CliResponse:
    """CLI handler for `architect-kernel assess-exposure` (PB-11 / L25 / L26 / AC22)."""
    if not incident_path.is_file():
        return _usage_error(
            "assess-exposure", str(incident_path), f"Incident file not found: {incident_path}"
        )
    try:
        raw = _load_structured(incident_path)
        if not isinstance(raw, dict):
            raise ValueError("Incident input must be a YAML/JSON object.")
        derivatives = [
            DerivativeRecord(
                derivative_id=str(d["derivative_id"]),
                location_ref=str(d.get("location_ref", "")),
                status=d["status"],
            )
            for d in raw.get("derivatives", [])
        ]
        l26_eff = l26_resume_act_ref or raw.get("l26_resume_act_ref")
        res = assess_late_exposure_after_revocation(
            artifact_ref=str(raw["artifact_ref"]),
            delivery_ref=str(raw["delivery_ref"]),
            revoked_at=str(raw["revoked_at"]),
            restitution_at=str(raw["restitution_at"]),
            notification_received_at=str(raw["notification_received_at"]),
            derivatives=derivatives,
            l26_resume_act_ref=str(l26_eff) if l26_eff else None,
        )
    except (ValueError, KeyError, TypeError) as exc:
        return _usage_error("assess-exposure", str(incident_path), str(exc))

    return CliResponse(
        command="assess-exposure",
        exit_code=res.exit_code,
        data={
            "incident_qualified": res.incident_qualified,
            "incident_status": res.incident_status,
            "playbook_ref": res.playbook_ref,
            "required_containment_act": res.required_containment_act,
            "required_resume_act": res.required_resume_act,
            "flows_suspended": res.flows_suspended,
            "reservation_preserved": res.reservation_preserved,
            "business_resume_permitted": res.business_resume_permitted,
            "chronology": res.chronology,
            "coverage_gaps": res.coverage_gaps,
        },
        findings=res.findings,
    )


def run_edd_grade(
    scenarios_path: pathlib.Path,
    trials_path: pathlib.Path,
    *,
    k: int = 3,
) -> CliResponse:
    """CLI handler for `architect-kernel edd-grade` (M1-03 pass@k / pass^k)."""
    if not scenarios_path.is_file():
        return _usage_error(
            "edd-grade", str(scenarios_path), f"Scenarios file not found: {scenarios_path}"
        )
    if not trials_path.is_file():
        return _usage_error(
            "edd-grade", str(trials_path), f"Trials file not found: {trials_path}"
        )
    try:
        scenarios = load_edd_scenarios(scenarios_path)
        raw = _load_structured(trials_path)
        if not isinstance(raw, dict) or not isinstance(raw.get("metadata"), dict):
            raise ValueError("Trials file must contain 'metadata' and 'trials' keys.")
        m = raw["metadata"]
        meta = EddRunMetadata(
            profile_id=str(m.get("profile_id", "")),
            host_name=str(m.get("host_name", "")),
            host_version=str(m.get("host_version", "")),
            model_id=str(m.get("model_id", "")),
            execution_timestamp_iso8601_tz=str(m.get("execution_timestamp_iso8601_tz", "")),
            framework_method_version=str(m.get("framework_method_version", "")),
        )
        trials = [
            EddTrialRecord(
                scenario_id=str(tr["scenario_id"]),
                trial_index=int(tr["trial_index"]),
                passed_human_or_expected=bool(tr["passed_human_or_expected"]),
                observed_flags=frozenset(str(fl) for fl in tr.get("observed_flags", [])),
                notes=str(tr.get("notes", "")),
            )
            for tr in raw.get("trials", [])
        ]
        report = grade_edd_run(scenarios=scenarios, trials=trials, metadata=meta, k=k)
    except (ValueError, KeyError, TypeError) as exc:
        return _usage_error("edd-grade", str(trials_path), str(exc))

    serialized_summaries = {
        sid: {
            "guardrail_critical": s.guardrail_critical,
            "trials_total": s.trials_total,
            "trials_passed": s.trials_passed,
            "k": s.k,
            "pass_at_k": str(s.pass_at_k),
            "pass_pow_k": str(s.pass_pow_k),
            "exact_all_k_rate": str(s.exact_all_k_rate),
            "dispersion_pass_rate_pct": str(s.dispersion_pass_rate_pct),
            "meets_gate": s.meets_gate,
            "grader_violations": s.grader_violations,
        }
        for sid, s in report.scenario_summaries.items()
    }
    return CliResponse(
        command="edd-grade",
        exit_code=report.exit_code,
        data={
            "k": report.k,
            "profile_id": report.metadata.profile_id,
            "host_name": report.metadata.host_name,
            "host_version": report.metadata.host_version,
            "model_id": report.metadata.model_id,
            "false_alarm_rate_pct": (
                str(report.false_alarm_rate_pct)
                if report.false_alarm_rate_pct is not None
                else None
            ),
            "scenarios": serialized_summaries,
        },
        findings=report.findings,
    )
