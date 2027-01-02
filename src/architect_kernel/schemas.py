"""JSON Schema Draft 2020-12 loader and semantic validators (B1-02, ADR-002)."""

from __future__ import annotations

import csv
import json
import pathlib
from functools import lru_cache
from typing import Any

from jsonschema import Draft202012Validator

from architect_kernel.contract import Finding, parse_strict_iso8601_tz

KNOWN_SCHEMAS: tuple[str, ...] = (
    "mandate",
    "head",
    "revision_manifest",
    "evidence",
    "decision",
    "profile",
    "cli_response_v1",
)


def default_schemas_dir() -> pathlib.Path:
    """Locate framework/schemas/ relative to the repository layout."""
    here = pathlib.Path(__file__).resolve()
    for parent in here.parents:
        candidate = parent / "framework" / "schemas"
        if candidate.is_dir():
            return candidate
    raise FileNotFoundError("Could not locate framework/schemas/ directory.")


@lru_cache(maxsize=16)
def load_schema(name: str, schemas_dir: pathlib.Path | None = None) -> dict[str, Any]:
    """Load and check a Draft 2020-12 schema by logical name."""
    if name not in KNOWN_SCHEMAS:
        raise ValueError(f"Unknown schema {name!r}; expected one of {KNOWN_SCHEMAS}.")
    base = schemas_dir if schemas_dir is not None else default_schemas_dir()
    schema_path = base / f"{name}.schema.json"
    raw = json.loads(schema_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"Schema {schema_path} must be a JSON object.")
    Draft202012Validator.check_schema(raw)
    return raw


def validate_against_schema(
    payload: Any,
    schema_name: str,
    artifact_ref: str,
    schemas_dir: pathlib.Path | None = None,
) -> list[Finding]:
    """Validate payload against Draft 2020-12 schema plus strict semantic checks."""
    schema = load_schema(schema_name, schemas_dir=schemas_dir)
    validator = Draft202012Validator(schema)
    findings: list[Finding] = []

    for err in sorted(validator.iter_errors(payload), key=lambda e: list(e.absolute_path)):
        path_str = ".".join(str(p) for p in err.absolute_path) or "<root>"
        findings.append(
            Finding(
                code="SCHEMA_VALIDATION_ERROR",
                severity="blocking",
                contract_ref=f"B1-02/{schema_name}.schema.json",
                artifact_ref=f"{artifact_ref}#{path_str}",
                message=err.message,
            )
        )

    # Extra semantic interval & timezone checks that regex alone cannot guarantee
    if schema_name == "evidence" and isinstance(payload, dict):
        interval = payload.get("validity_interval")
        if isinstance(interval, dict):
            start_raw = interval.get("start")
            end_raw = interval.get("end")
            if isinstance(start_raw, str) and isinstance(end_raw, str):
                try:
                    start_dt = parse_strict_iso8601_tz(start_raw)
                    end_dt = parse_strict_iso8601_tz(end_raw)
                    if start_dt >= end_dt:
                        findings.append(
                            Finding(
                                code="INVALID_TEMPORAL_INTERVAL",
                                severity="blocking",
                                contract_ref="ADR-002/AC20",
                                artifact_ref=f"{artifact_ref}#validity_interval",
                                message=(
                                    f"Interval start ({start_raw}) must be strictly before "
                                    f"end ({end_raw})."
                                ),
                            )
                        )
                except ValueError as exc:
                    findings.append(
                        Finding(
                            code="INVALID_ISO8601_TIMESTAMP",
                            severity="blocking",
                            contract_ref="ADR-002/AC20",
                            artifact_ref=f"{artifact_ref}#validity_interval",
                            message=str(exc),
                        )
                    )

    if schema_name == "head" and isinstance(payload, dict):
        pub = payload.get("published_at")
        if isinstance(pub, str):
            try:
                parse_strict_iso8601_tz(pub)
            except ValueError as exc:
                findings.append(
                    Finding(
                        code="INVALID_ISO8601_TIMESTAMP",
                        severity="blocking",
                        contract_ref="ADR-002/HEAD",
                        artifact_ref=f"{artifact_ref}#published_at",
                        message=str(exc),
                    )
                )

    if schema_name == "decision" and isinstance(payload, dict):
        decided = payload.get("decided_at")
        if isinstance(decided, str):
            try:
                parse_strict_iso8601_tz(decided)
            except ValueError as exc:
                findings.append(
                    Finding(
                        code="INVALID_ISO8601_TIMESTAMP",
                        severity="blocking",
                        contract_ref="TR24/AC09",
                        artifact_ref=f"{artifact_ref}#decided_at",
                        message=str(exc),
                    )
                )

    return findings


def load_evidence_csv_as_records(csv_path: pathlib.Path) -> list[dict[str, Any]]:
    """Convert canonical 5D evidence.csv rows into evidence.schema.json records."""
    records: list[dict[str, Any]] = []
    with csv_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            start_val = (row.get("valid_from_iso8601_tz") or "").strip()
            end_val = (row.get("valid_until_iso8601_tz") or "").strip()
            validity_interval: dict[str, Any] | None = None
            if start_val or end_val:
                validity_interval = {
                    "start": start_val,
                    "end": end_val,
                    "start_inclusive": True,
                    "end_inclusive": False,
                }
            redact_raw = (row.get("redact_existence_for_unauthorized") or "false").strip().lower()
            record: dict[str, Any] = {
                "evidence_ref": (row.get("evidence_ref") or "").strip(),
                "availability": (row.get("availability") or "").strip(),
                "completeness": (row.get("completeness") or "").strip(),
                "covered_scope": (row.get("covered_scope") or "").strip() or None,
                "uncovered_scope": (row.get("uncovered_scope") or "").strip() or None,
                "temporal_validity": (row.get("temporal_validity") or "").strip(),
                "validity_interval": validity_interval,
                "authorization": (row.get("authorization") or "").strip(),
                "redact_existence_for_unauthorized": redact_raw == "true",
                "provenance": (row.get("provenance") or "").strip(),
            }
            subject = (row.get("subject") or "").strip()
            if subject:
                record["subject"] = subject
            records.append(record)
    return records
