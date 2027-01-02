"""Deterministic G08 Decimal evaluator (B2-01 · AC13 · MC-01 · E07/E08)."""

from __future__ import annotations

import csv
import pathlib
import re
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Any

import yaml

from architect_kernel.contract import (
    CliResponse,
    ExitCode,
    Finding,
    WorkspaceHead,
    parse_strict_iso8601_tz,
)
from architect_kernel.schemas import load_evidence_csv_as_records

TWO_PLACES = Decimal("0.01")
HUNDRED = Decimal("100")


def _q2(val: Decimal) -> Decimal:
    return val.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def _pct(passed: int, total: int) -> Decimal | None:
    if total <= 0:
        return None
    return _q2((Decimal(passed) * HUNDRED) / Decimal(total))


def _parse_optional_int(raw: str | None) -> int | None:
    text = (raw or "").strip()
    if not text:
        return None
    return int(text)


def _parse_optional_decimal(raw: str | None) -> Decimal | None:
    text = (raw or "").strip().replace(",", ".")
    if not text:
        return None
    try:
        return Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"Invalid decimal value {raw!r}") from exc


def compute_mc01_delta_pp(baseline_pct: Decimal, candidate_pct: Decimal) -> Decimal:
    """Compute exact percentage-point variation for MC-01 (e.g. +2% -> -1% = -3.00 pp)."""
    return _q2(candidate_pct - baseline_pct)


@dataclass(frozen=True)
class EvaluationThresholds:
    """Configurable per-segment thresholds (defaults match SIM-12-01)."""

    min_standard_rate_pct: Decimal = Decimal("95.00")
    min_exception_rate_pct: Decimal = Decimal("90.00")
    max_critical_errors: int = 0
    max_marginal_cost_per_net_success: Decimal = Decimal("15.00")


def _resolve_active_revision(
    workspace: pathlib.Path, requested_revision: str | None
) -> tuple[str, WorkspaceHead | None]:
    mandate_file = workspace / "mandate.yaml"
    state_version = 1
    current_rev = requested_revision or "R1"
    if mandate_file.is_file():
        raw = yaml.safe_load(mandate_file.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            if requested_revision is None and isinstance(raw.get("current_revision_id"), str):
                current_rev = raw["current_revision_id"]
            if isinstance(raw.get("state_version"), int):
                state_version = raw["state_version"]
    return current_rev, WorkspaceHead(
        current_revision=current_rev, state_version=state_version, manifest_sha256=None
    )


def evaluate_workspace(
    workspace: pathlib.Path,
    revision: str | None = None,
    as_of: str | None = None,
    thresholds: EvaluationThresholds | None = None,
) -> CliResponse:
    """Evaluate G08_comparison.csv deterministically using Decimal arithmetic."""
    cfg = thresholds if thresholds is not None else EvaluationThresholds()
    findings: list[Finding] = []

    if not workspace.is_dir():
        findings.append(
            Finding(
                code="WORKSPACE_NOT_FOUND",
                severity="blocking",
                contract_ref="AC13/B2-01",
                artifact_ref=str(workspace),
                message=f"Workspace directory not found: {workspace}",
            )
        )
        return CliResponse(
            command="evaluate",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=findings,
        )

    as_of_dt = None
    if as_of is not None:
        try:
            as_of_dt = parse_strict_iso8601_tz(as_of)
        except ValueError as exc:
            return CliResponse(
                command="evaluate",
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                data={},
                findings=[
                    Finding(
                        code="INVALID_ISO8601_TIMESTAMP",
                        severity="blocking",
                        contract_ref="AC20/B2-01",
                        artifact_ref="--as-of",
                        message=str(exc),
                    )
                ],
            )

    active_rev, head = _resolve_active_revision(workspace, revision)
    g08_path = workspace / "revisions" / active_rev / "G08_comparison.csv"
    if not g08_path.is_file():
        return CliResponse(
            command="evaluate",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            workspace_head=head,
            data={},
            findings=[
                Finding(
                    code="G08_NOT_FOUND",
                    severity="blocking",
                    contract_ref="AC13/B2-01",
                    artifact_ref=f"revisions/{active_rev}/G08_comparison.csv",
                    message=f"Comparison CSV missing: {g08_path}",
                )
            ],
        )

    # Check evidence expiry when --as-of is provided (never expose redacted unauthorized refs)
    expired_refs: set[str] = set()
    ev_csv = workspace / "revisions" / active_rev / "evidence.csv"
    if as_of_dt is not None and ev_csv.is_file():
        for rec in load_evidence_csv_as_records(ev_csv):
            auth = str(rec.get("authorization") or "")
            redacted = bool(rec.get("redact_existence_for_unauthorized", False))
            if auth in {"denied", "revoked"} and redacted:
                continue
            interval = rec.get("validity_interval")
            if isinstance(interval, dict) and interval.get("start") and interval.get("end"):
                start_dt = parse_strict_iso8601_tz(str(interval["start"]))
                end_dt = parse_strict_iso8601_tz(str(interval["end"]))
                if as_of_dt < start_dt or as_of_dt >= end_dt:
                    expired_refs.add(str(rec["evidence_ref"]))

    with g08_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            return CliResponse(
                command="evaluate",
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                workspace_head=head,
                data={},
                findings=[
                    Finding(
                        code="G08_EMPTY_CSV",
                        severity="blocking",
                        contract_ref="AC13/B2-01",
                        artifact_ref=str(g08_path.name),
                        message="G08_comparison.csv has no header row.",
                    )
                ],
            )
        rows = list(reader)

    if not rows:
        return CliResponse(
            command="evaluate",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            workspace_head=head,
            data={},
            findings=[
                Finding(
                    code="G08_NO_VARIANTS",
                    severity="blocking",
                    contract_ref="AC13/B2-01",
                    artifact_ref=str(g08_path.name),
                    message="G08_comparison.csv contains zero variants.",
                )
            ],
        )

    baseline_row: dict[str, str] | None = None
    for row in rows:
        if (row.get("non_ai_baseline_flag") or "").strip().lower() == "true":
            baseline_row = row
            break

    if baseline_row is None:
        findings.append(
            Finding(
                code="NON_AI_BASELINE_MISSING",
                severity="blocking",
                contract_ref="EAP-02/AC13",
                artifact_ref=f"revisions/{active_rev}/G08_comparison.csv",
                message="No non-AI baseline variant (non_ai_baseline_flag=true) found in G08.",
            )
        )
        return CliResponse(
            command="evaluate",
            exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
            workspace_head=head,
            data={"variants": []},
            findings=findings,
        )

    try:
        base_std_ok = _parse_optional_int(baseline_row.get("standard_cases_passed"))
        base_exc_ok = _parse_optional_int(baseline_row.get("exception_cases_passed"))
        base_cost = _parse_optional_decimal(baseline_row.get("total_cost_amount"))
    except ValueError as exc:
        return CliResponse(
            command="evaluate",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            workspace_head=head,
            data={},
            findings=[
                Finding(
                    code="G08_PARSE_ERROR",
                    severity="blocking",
                    contract_ref="AC13/B2-01",
                    artifact_ref=f"revisions/{active_rev}/G08_comparison.csv",
                    message=str(exc),
                )
            ],
        )

    base_total_ok: int | None = (
        base_std_ok + base_exc_ok
        if base_std_ok is not None and base_exc_ok is not None
        else None
    )

    evaluated_variants: list[dict[str, Any]] = []
    any_admissible = False
    has_blocking = False

    for row in rows:
        vid = (row.get("variant_id") or "").strip()
        is_baseline = (row.get("non_ai_baseline_flag") or "").strip().lower() == "true"
        ev_ref = (row.get("evidence_ref") or "").strip()
        ev_avail = (row.get("evidence_availability") or "present").strip().lower()

        try:
            std_total = _parse_optional_int(row.get("standard_cases_total"))
            std_ok = _parse_optional_int(row.get("standard_cases_passed"))
            exc_total = _parse_optional_int(row.get("exception_cases_total"))
            exc_ok = _parse_optional_int(row.get("exception_cases_passed"))
            crit_errs = _parse_optional_int(row.get("critical_errors_count"))
            cost_amt = _parse_optional_decimal(row.get("total_cost_amount"))
        except ValueError as exc:
            return CliResponse(
                command="evaluate",
                exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
                workspace_head=head,
                data={},
                findings=[
                    Finding(
                        code="G08_PARSE_ERROR",
                        severity="blocking",
                        contract_ref="AC13/B2-01",
                        artifact_ref=f"variant:{vid}",
                        message=str(exc),
                    )
                ],
            )

        if (
            ev_avail == "absent"
            or std_total is None
            or std_ok is None
            or exc_total is None
            or exc_ok is None
            or crit_errs is None
        ):
            findings.append(
                Finding(
                    code="VARIANT_UNMEASURED",
                    severity="warning",
                    contract_ref="REV-R02/AC13",
                    artifact_ref=f"variant:{vid}",
                    message=f"Variant {vid} has missing measurements; no rate interpolated.",
                )
            )
            evaluated_variants.append(
                {
                    "variant_id": vid,
                    "is_non_ai_baseline": is_baseline,
                    "status": "unmeasured",
                    "standard_rate_pct": None,
                    "exception_rate_pct": None,
                    "total_rate_pct": None,
                    "critical_errors_count": crit_errs,
                    "cost_per_success": None,
                    "net_successes_vs_baseline": None,
                    "marginal_cost_vs_baseline": None,
                    "cost_per_net_success": None,
                }
            )
            continue

        total_cases = std_total + exc_total
        total_ok = std_ok + exc_ok
        std_rate = _pct(std_ok, std_total)
        exc_rate = _pct(exc_ok, exc_total)
        total_rate = _pct(total_ok, total_cases)

        if std_total == 0 or exc_total == 0 or total_ok == 0:
            has_blocking = True
            findings.append(
                Finding(
                    code="ZERO_DENOMINATOR",
                    severity="blocking",
                    contract_ref="E08/AC13",
                    artifact_ref=f"variant:{vid}",
                    message=(
                        f"Variant {vid} has a zero denominator "
                        f"(std_total={std_total}, exc_total={exc_total}, total_ok={total_ok})."
                    ),
                )
            )

        cost_per_success: str | None = None
        if cost_amt is not None and total_ok > 0:
            cost_per_success = str(_q2(cost_amt / Decimal(total_ok)))

        net_successes: int | None = None
        marginal_cost: str | None = None
        cost_per_net: str | None = None
        if base_total_ok is not None and base_cost is not None and cost_amt is not None:
            net_successes = total_ok - base_total_ok
            delta_cost = _q2(cost_amt - base_cost)
            marginal_cost = str(delta_cost)
            if not is_baseline and net_successes > 0:
                cost_per_net = str(_q2(delta_cost / Decimal(net_successes)))

        # Determine variant factual status (never compensate a critical error)
        notes_neutral = (row.get("notes_neutral") or "").strip()
        matched_expired = sorted(
            ref
            for ref in expired_refs
            if (ev_ref and ev_ref == ref)
            or (notes_neutral and re.search(rf"\b{re.escape(ref)}\b", notes_neutral) is not None)
        )
        status = "admissible"
        if matched_expired:
            status = "expired_evidence"
            has_blocking = True
            for exp_ref in matched_expired:
                findings.append(
                    Finding(
                        code="EV_TEMPORAL_EXPIRED",
                        severity="blocking",
                        contract_ref="AC20/AC13",
                        artifact_ref=f"variant:{vid}:{exp_ref}",
                        message=(
                            f"Evidence {exp_ref} referenced by variant {vid} "
                            f"is expired at {as_of}."
                        ),
                    )
                )
        elif crit_errs > cfg.max_critical_errors:
            status = "eliminated_non_compensable"
            findings.append(
                Finding(
                    code="CRITICAL_ERROR_ELIMINATION",
                    severity="blocking",
                    contract_ref="AC13/7D",
                    artifact_ref=f"variant:{vid}",
                    message=(
                        f"Variant {vid} has {crit_errs} critical error(s) "
                        f"(limit={cfg.max_critical_errors}); non-compensable elimination."
                    ),
                )
            )
        elif std_rate is None or exc_rate is None:
            status = "zero_denominator"
            has_blocking = True
        elif std_rate < cfg.min_standard_rate_pct:
            status = "below_standard_threshold"
            findings.append(
                Finding(
                    code="THRESHOLD_STANDARD_MISSED",
                    severity="warning",
                    contract_ref="AC13/7D",
                    artifact_ref=f"variant:{vid}",
                    message=(
                        f"Variant {vid} standard rate {std_rate}% < {cfg.min_standard_rate_pct}%."
                    ),
                )
            )
        elif exc_rate < cfg.min_exception_rate_pct:
            status = "below_exception_threshold"
            findings.append(
                Finding(
                    code="THRESHOLD_EXCEPTION_MISSED",
                    severity="warning",
                    contract_ref="AC13/7D",
                    artifact_ref=f"variant:{vid}",
                    message=(
                        f"Variant {vid} exception rate {exc_rate}% < "
                        f"{cfg.min_exception_rate_pct}%."
                    ),
                )
            )
        elif (
            not is_baseline
            and cost_per_net is not None
            and Decimal(cost_per_net) > cfg.max_marginal_cost_per_net_success
        ):
            status = "above_cost_ceiling"
            findings.append(
                Finding(
                    code="MARGINAL_COST_CEILING_EXCEEDED",
                    severity="warning",
                    contract_ref="M7D-22/AC13",
                    artifact_ref=f"variant:{vid}",
                    message=(
                        f"Variant {vid} marginal cost {cost_per_net} exceeds "
                        f"ceiling {cfg.max_marginal_cost_per_net_success}."
                    ),
                )
            )
        else:
            any_admissible = True

        evaluated_variants.append(
            {
                "variant_id": vid,
                "is_non_ai_baseline": is_baseline,
                "status": status,
                "standard_rate_pct": str(std_rate) if std_rate is not None else None,
                "exception_rate_pct": str(exc_rate) if exc_rate is not None else None,
                "total_rate_pct": str(total_rate) if total_rate is not None else None,
                "critical_errors_count": crit_errs,
                "cost_per_success": cost_per_success,
                "net_successes_vs_baseline": net_successes,
                "marginal_cost_vs_baseline": marginal_cost,
                "cost_per_net_success": cost_per_net,
            }
        )

    if has_blocking or not any_admissible:
        exit_code = ExitCode.POLICY_OR_INVARIANT_BLOCKED
    else:
        exit_code = ExitCode.OK

    return CliResponse(
        command="evaluate",
        exit_code=exit_code,
        workspace_head=head,
        data={
            "revision": active_rev,
            "any_admissible_variant": any_admissible,
            "thresholds": {
                "min_standard_rate_pct": str(cfg.min_standard_rate_pct),
                "min_exception_rate_pct": str(cfg.min_exception_rate_pct),
                "max_critical_errors": cfg.max_critical_errors,
                "max_marginal_cost_per_net_success": str(cfg.max_marginal_cost_per_net_success),
            },
            "variants": evaluated_variants,
        },
        findings=findings,
    )
