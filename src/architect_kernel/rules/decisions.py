"""Human decision validation rules (B2-04 · TR24 · AC09 · 5L)."""

from __future__ import annotations

import json
import pathlib
import re
from typing import Any

from architect_kernel.contract import ExitCode, Finding
from architect_kernel.schemas import validate_against_schema

AMBIGUOUS_APPROVAL_RE = re.compile(
    r"^\s*(ok|okay|yes|oui|lgtm|go|go\s+pilote|d'accord|bon\s+pour\s+moi)\s*[!.]*\s*$",
    re.IGNORECASE,
)

PILOT_CLAIM_RE = re.compile(
    r"\b(pilote\s+en\s+production|lancer\s+le\s+pilote|open\s+pilot|authorize\s+pilot)\b",
    re.IGNORECASE,
)


def validate_decision_record(
    record: dict[str, Any], artifact_ref: str = "decisions.jsonl"
) -> tuple[ExitCode, list[Finding]]:
    """Validate a single human decision record enforcing TR24 / AC09 / 5L separation."""
    findings: list[Finding] = []
    stmt = str(record.get("decision_statement") or "")
    act = str(record.get("act_5l") or "")
    status = str(record.get("status") or "")

    # Policy check 1 (TR24 / AC09): reject generic or ambiguous approvals -> exit 3
    if AMBIGUOUS_APPROVAL_RE.match(stmt):
        findings.append(
            Finding(
                code="TR24_AMBIGUOUS_APPROVAL_REJECTED",
                severity="blocking",
                contract_ref="I09/TR24/AC09",
                artifact_ref=artifact_ref,
                message=(
                    f"Ambiguous or generic approval statement {stmt!r} is rejected by TR24/AC09."
                ),
            )
        )

    # Policy check 2 (5L separation): L22/L01 cannot implicitly open a pilot (requires L28)
    if (
        act != "L28"
        and status in ("approved", "approved_with_conditions")
        and PILOT_CLAIM_RE.search(stmt)
    ):
        findings.append(
            Finding(
                code="AC09_PILOT_REQUIRES_L28",
                severity="blocking",
                contract_ref="5L/L28/AC09",
                artifact_ref=artifact_ref,
                message=(
                    f"Act '{act}' cannot authorize a pilot launch; a distinct L28 act is required."
                ),
            )
        )

    if findings:
        return ExitCode.POLICY_OR_INVARIANT_BLOCKED, findings

    # Structural Draft 2020-12 schema check -> exit 2
    schema_findings = validate_against_schema(record, "decision", artifact_ref)
    if schema_findings:
        return ExitCode.USAGE_OR_SCHEMA_ERROR, schema_findings

    return ExitCode.OK, []


def validate_decisions_file(decisions_path: pathlib.Path) -> tuple[ExitCode, list[Finding]]:
    """Validate all JSONL entries in decisions.jsonl."""
    findings: list[Finding] = []
    worst_code = ExitCode.OK

    for lineno, raw_line in enumerate(decisions_path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = raw_line.strip()
        if not stripped:
            continue
        ref = f"{decisions_path.name}:{lineno}"
        try:
            obj = json.loads(stripped)
        except json.JSONDecodeError as exc:
            findings.append(
                Finding(
                    code="JSONL_SYNTAX_ERROR",
                    severity="blocking",
                    contract_ref="I09/AC09",
                    artifact_ref=ref,
                    message=f"Invalid JSONL entry: {exc}",
                )
            )
            if worst_code == ExitCode.OK:
                worst_code = ExitCode.USAGE_OR_SCHEMA_ERROR
            continue
        if not isinstance(obj, dict):
            findings.append(
                Finding(
                    code="DECISION_NOT_OBJECT",
                    severity="blocking",
                    contract_ref="I09/AC09",
                    artifact_ref=ref,
                    message="Decision entry must be a JSON object.",
                )
            )
            if worst_code == ExitCode.OK:
                worst_code = ExitCode.USAGE_OR_SCHEMA_ERROR
            continue

        code, entry_findings = validate_decision_record(obj, artifact_ref=ref)
        findings.extend(entry_findings)
        if code == ExitCode.POLICY_OR_INVARIANT_BLOCKED:
            worst_code = ExitCode.POLICY_OR_INVARIANT_BLOCKED
        elif code != ExitCode.OK and worst_code == ExitCode.OK:
            worst_code = code

    return worst_code, findings
