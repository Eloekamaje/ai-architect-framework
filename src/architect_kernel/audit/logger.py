"""Append-only I10 audit.jsonl logger with fail-closed AC10 enforcement (exit 5)."""

from __future__ import annotations

import json
import os
import pathlib
import uuid
from typing import Any

from architect_kernel.contract import (
    ExitCode,
    Finding,
    parse_strict_iso8601_tz,
    utc_now_iso8601,
)


class AuditUnavailableError(Exception):
    """Raised when audit.jsonl cannot be opened, written or fsynced (AC10 -> exit 5)."""

    def __init__(self, message: str, artifact_ref: str = "audit.jsonl") -> None:
        super().__init__(message)
        self.exit_code = ExitCode.AUDIT_OR_INTEGRITY_FAILURE
        self.finding = Finding(
            code="AUDIT_LOG_UNAVAILABLE",
            severity="fatal",
            contract_ref="I10/AC10",
            artifact_ref=artifact_ref,
            message=message,
        )


def ensure_audit_writable(audit_path: pathlib.Path) -> None:
    """Pre-check that audit.jsonl can be written before any workspace mutation (AC10)."""
    if audit_path.exists() and audit_path.is_dir():
        raise AuditUnavailableError(
            f"Audit path is a directory, not a writable file: {audit_path}",
            artifact_ref=str(audit_path),
        )
    if not audit_path.parent.is_dir():
        raise AuditUnavailableError(
            f"Parent directory for audit.jsonl does not exist: {audit_path.parent}",
            artifact_ref=str(audit_path),
        )
    try:
        with audit_path.open("a", encoding="utf-8") as handle:
            handle.flush()
            os.fsync(handle.fileno())
    except OSError as exc:
        raise AuditUnavailableError(
            f"Audit log unavailable or not writable ({audit_path}): {exc}",
            artifact_ref=str(audit_path),
        ) from exc


def append_audit_event(
    audit_path: pathlib.Path,
    *,
    event_type: str,
    command: str,
    actor: str,
    artifact_ref: str,
    outcome: str,
    occurred_at: str | None = None,
    details: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Append a single I10 audit record with occurred_at & received_at (fsynced; fail-closed)."""
    received_at = utc_now_iso8601()
    eff_occurred = occurred_at if occurred_at is not None else received_at
    parse_strict_iso8601_tz(eff_occurred)
    parse_strict_iso8601_tz(received_at)

    ensure_audit_writable(audit_path)

    record: dict[str, Any] = {
        "event_id": f"AUD-{uuid.uuid4().hex[:12]}",
        "event_type": event_type,
        "occurred_at": eff_occurred,
        "received_at": received_at,
        "command": command,
        "actor": actor,
        "artifact_ref": artifact_ref,
        "outcome": outcome,
        "details": details if details is not None else {},
    }
    line = json.dumps(record, ensure_ascii=False) + "\n"
    try:
        with audit_path.open("a", encoding="utf-8") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())
    except OSError as exc:
        raise AuditUnavailableError(
            f"Failed to append to audit log ({audit_path}): {exc}",
            artifact_ref=str(audit_path),
        ) from exc
    return record
