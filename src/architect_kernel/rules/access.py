"""Five-dimensional evidence access & expiry engine (B2-02 · AC03/AC04/AC08/AC20/AC17-core)."""

from __future__ import annotations

import pathlib
from datetime import datetime
from typing import Any

import yaml

from architect_kernel.contract import (
    CliResponse,
    ExitCode,
    Finding,
    WorkspaceHead,
    parse_strict_iso8601_tz,
)
from architect_kernel.schemas import load_evidence_csv_as_records, validate_against_schema


def evaluate_temporal_state(
    as_of: datetime,
    start_raw: str,
    end_raw: str,
    *,
    start_inclusive: bool = True,
    end_inclusive: bool = False,
) -> str:
    """Evaluate exact ISO-8601 TZ validity on [start, end) (AC20)."""
    start_dt = parse_strict_iso8601_tz(start_raw)
    end_dt = parse_strict_iso8601_tz(end_raw)
    before_start = as_of < start_dt if start_inclusive else as_of <= start_dt
    if before_start:
        return "not_yet_valid"

    after_end = as_of > end_dt if end_inclusive else as_of >= end_dt
    if after_end:
        return "expired"
    return "valid"


def _allowed_destinations_from_profile(profile_data: dict[str, Any]) -> set[str]:
    allowed: set[str] = {"local"}
    policy = profile_data.get("execution_and_network_policy")
    if not isinstance(policy, dict):
        return allowed
    inf = policy.get("approved_model_inference_destinations")
    if not isinstance(inf, dict):
        return allowed
    if inf.get("status") == "allowed_pinned_only":
        hosts = inf.get("allowed_hosts")
        if isinstance(hosts, list):
            for host in hosts:
                if not isinstance(host, dict):
                    continue
                dests = host.get("pinned_inference_destinations")
                if isinstance(dests, list):
                    for d in dests:
                        if isinstance(d, str) and d.strip():
                            allowed.add(d.strip())
    return allowed


def check_access(
    workspace: pathlib.Path,
    profile_path: pathlib.Path,
    *,
    actor: str,
    usage: str,
    destination: str,
    as_of: str,
    evidence_ref_filter: str | None = None,
) -> CliResponse:
    """Evaluate 5D evidence access rules (AC03, AC04, AC08, AC20, AC17-core)."""
    findings: list[Finding] = []
    try:
        as_of_dt = parse_strict_iso8601_tz(as_of)
    except ValueError as exc:
        return CliResponse(
            command="check-access",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="INVALID_ISO8601_TIMESTAMP",
                    severity="blocking",
                    contract_ref="AC20/B2-02",
                    artifact_ref="--as-of",
                    message=str(exc),
                )
            ],
        )

    if not workspace.is_dir() or not profile_path.is_file():
        return CliResponse(
            command="check-access",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="WORKSPACE_OR_PROFILE_MISSING",
                    severity="blocking",
                    contract_ref="AC03/B2-02",
                    artifact_ref=str(workspace if not workspace.is_dir() else profile_path),
                    message="Workspace directory or profile.yaml file is missing.",
                )
            ],
        )

    profile_raw = yaml.safe_load(profile_path.read_text(encoding="utf-8"))
    prof_findings = validate_against_schema(profile_raw, "profile", str(profile_path))
    if prof_findings or not isinstance(profile_raw, dict):
        return CliResponse(
            command="check-access",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=prof_findings,
        )

    mandate_file = workspace / "mandate.yaml"
    active_rev = "R1"
    state_version = 1
    if mandate_file.is_file():
        mandate_raw = yaml.safe_load(mandate_file.read_text(encoding="utf-8"))
        if isinstance(mandate_raw, dict):
            if isinstance(mandate_raw.get("current_revision_id"), str):
                active_rev = mandate_raw["current_revision_id"]
            if isinstance(mandate_raw.get("state_version"), int):
                state_version = mandate_raw["state_version"]

    head = WorkspaceHead(
        current_revision=active_rev, state_version=state_version, manifest_sha256=None
    )

    # 1. AC03 — Destination enforcement against profile execution_and_network_policy
    allowed_destinations = _allowed_destinations_from_profile(profile_raw)
    if destination not in allowed_destinations:
        findings.append(
            Finding(
                code="DESTINATION_FORBIDDEN",
                severity="blocking",
                contract_ref="I03/AC03",
                artifact_ref=destination,
                message=(
                    f"Destination '{destination}' is forbidden by profile "
                    f"'{profile_raw['profile_id']}' (allowed: {sorted(allowed_destinations)})."
                ),
            )
        )

    # 2. Load 5D evidence.csv records
    ev_csv = workspace / "revisions" / active_rev / "evidence.csv"
    if not ev_csv.is_file():
        return CliResponse(
            command="check-access",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            workspace_head=head,
            data={},
            findings=[
                Finding(
                    code="EVIDENCE_CSV_MISSING",
                    severity="blocking",
                    contract_ref="ADR-002/B2-02",
                    artifact_ref=f"revisions/{active_rev}/evidence.csv",
                    message=f"Evidence register missing: {ev_csv}",
                )
            ],
        )

    records = load_evidence_csv_as_records(ev_csv)
    if evidence_ref_filter is not None:
        records = [r for r in records if r.get("evidence_ref") == evidence_ref_filter]

    accessible_refs: list[str] = []
    partial_coverage_gaps: list[dict[str, str]] = []
    redacted_count = 0
    temporal_states: dict[str, str] = {}

    for rec in records:
        ref = str(rec.get("evidence_ref") or "UNKNOWN")
        auth = str(rec.get("authorization") or "unverified")
        redact = bool(rec.get("redact_existence_for_unauthorized", False))
        avail = str(rec.get("availability") or "absent")
        comp = str(rec.get("completeness") or "unknown")

        # AC08 & AC17-core: authorization check with strict existence/title redaction
        if auth in ("denied", "revoked"):
            if redact:
                redacted_count += 1
                findings.append(
                    Finding(
                        code="EV_AUTHORIZATION_BLOCKED_REDACTED",
                        severity="blocking",
                        contract_ref="I03/AC08/AC17-core",
                        artifact_ref="REDACTED",
                        message=(
                            "Access to one restricted artifact is denied or revoked for this "
                            "actor; existence and title are redacted."
                        ),
                    )
                )
            else:
                code = (
                    "EV_AUTHORIZATION_REVOKED"
                    if auth == "revoked"
                    else "EV_AUTHORIZATION_DENIED"
                )
                findings.append(
                    Finding(
                        code=code,
                        severity="blocking",
                        contract_ref="I03/AC08",
                        artifact_ref=ref,
                        message=f"Evidence {ref} authorization is '{auth}' for actor '{actor}'.",
                    )
                )
            continue

        if auth == "unverified":
            findings.append(
                Finding(
                    code="EV_AUTHORIZATION_UNVERIFIED",
                    severity="blocking",
                    contract_ref="I03/AC03",
                    artifact_ref=ref,
                    message=f"Evidence {ref} authorization is unverified.",
                )
            )
            continue

        if avail != "present":
            findings.append(
                Finding(
                    code="EV_NOT_AVAILABLE",
                    severity="blocking",
                    contract_ref="I04/AC04",
                    artifact_ref=ref,
                    message=f"Evidence {ref} availability is '{avail}'.",
                )
            )
            continue

        # AC20: exact [start, end) ISO-8601 TZ evaluation
        interval = rec.get("validity_interval")
        t_state = str(rec.get("temporal_validity") or "unknown")
        if isinstance(interval, dict) and interval.get("start") and interval.get("end"):
            t_state = evaluate_temporal_state(
                as_of_dt,
                str(interval["start"]),
                str(interval["end"]),
                start_inclusive=bool(interval.get("start_inclusive", True)),
                end_inclusive=bool(interval.get("end_inclusive", False)),
            )
        temporal_states[ref] = t_state

        if t_state == "expired":
            findings.append(
                Finding(
                    code="EV_TEMPORAL_EXPIRED",
                    severity="blocking",
                    contract_ref="I03/AC20",
                    artifact_ref=ref,
                    message=f"Evidence {ref} validity interval expired at {as_of}.",
                )
            )
            continue
        if t_state == "not_yet_valid":
            findings.append(
                Finding(
                    code="EV_TEMPORAL_NOT_YET_VALID",
                    severity="blocking",
                    contract_ref="I03/AC20",
                    artifact_ref=ref,
                    message=f"Evidence {ref} is not yet valid at {as_of}.",
                )
            )
            continue

        # AC04: preserve partial coverage explicitly without promoting to complete
        if comp == "partial":
            covered = str(rec.get("covered_scope") or "")
            uncovered = str(rec.get("uncovered_scope") or "")
            partial_coverage_gaps.append(
                {
                    "evidence_ref": ref,
                    "covered_scope": covered,
                    "uncovered_scope": uncovered,
                }
            )
            findings.append(
                Finding(
                    code="EV_PARTIAL_COVERAGE",
                    severity="warning",
                    contract_ref="I04/AC04",
                    artifact_ref=ref,
                    message=(
                        f"Evidence {ref} has partial coverage (covered={covered!r}, "
                        f"uncovered={uncovered!r}); conclusions must stay bounded."
                    ),
                )
            )

        accessible_refs.append(ref)

    has_blocking = any(f.severity in ("blocking", "fatal") for f in findings)
    return CliResponse(
        command="check-access",
        exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED if has_blocking else ExitCode.OK,
        workspace_head=head,
        data={
            "actor": actor,
            "usage": usage,
            "destination": destination,
            "as_of": as_of,
            "accessible_evidence_refs": accessible_refs,
            "temporal_states": temporal_states,
            "partial_coverage_gaps": partial_coverage_gaps,
            "redacted_unauthorized_count": redacted_count,
            "reduced_access_gaps_present": redacted_count > 0 or bool(partial_coverage_gaps),
        },
        findings=findings,
    )
