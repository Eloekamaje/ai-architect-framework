"""CLI Contract v1.0 types, exit codes, timestamps and formatters (ADR-007)."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import IntEnum
from typing import Any, Literal

from architect_kernel import CONTRACT_VERSION, __version__

ISO8601_TZ_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$"
)

ResponseStatus = Literal["ok", "blocked", "conflict", "error"]
FindingSeverity = Literal["info", "warning", "blocking", "fatal"]


class ExitCode(IntEnum):
    """Immutable semantic exit codes for CLI Contract v1.x (ADR-007)."""

    OK = 0
    INTERNAL_ERROR = 1
    USAGE_OR_SCHEMA_ERROR = 2
    POLICY_OR_INVARIANT_BLOCKED = 3
    CONCURRENCY_CONFLICT = 4
    AUDIT_OR_INTEGRITY_FAILURE = 5


def status_for_exit_code(exit_code: ExitCode) -> ResponseStatus:
    """Map semantic exit code to contract status enum."""
    if exit_code == ExitCode.OK:
        return "ok"
    if exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED:
        return "blocked"
    if exit_code == ExitCode.CONCURRENCY_CONFLICT:
        return "conflict"
    return "error"


def utc_now_iso8601() -> str:
    """Return current UTC timestamp in strict ISO-8601 format with explicit offset."""
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_strict_iso8601_tz(value: str) -> datetime:
    """Parse an ISO-8601 timestamp requiring an explicit timezone offset or 'Z'."""
    if not isinstance(value, str) or not ISO8601_TZ_RE.match(value):
        raise ValueError(
            f"Timestamp must be ISO-8601 with explicit timezone offset (got {value!r})."
        )
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"Timestamp is missing timezone offset (got {value!r}).")
    return parsed


@dataclass(frozen=True)
class Finding:
    """Structured finding inside CLI Contract v1.0 stdout envelope."""

    code: str
    severity: FindingSeverity
    contract_ref: str
    artifact_ref: str
    message: str

    def to_dict(self) -> dict[str, str]:
        return {
            "code": self.code,
            "severity": self.severity,
            "contract_ref": self.contract_ref,
            "artifact_ref": self.artifact_ref,
            "message": self.message,
        }


@dataclass(frozen=True)
class WorkspaceHead:
    """Workspace HEAD summary embedded in CLI Contract v1.0 responses."""

    current_revision: str
    state_version: int
    manifest_sha256: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "current_revision": self.current_revision,
            "state_version": self.state_version,
            "manifest_sha256": self.manifest_sha256,
        }


@dataclass(frozen=True)
class CliResponse:
    """Canonical JSON stdout envelope for CLI Contract v1.0 (ADR-007)."""

    command: str
    exit_code: ExitCode
    data: dict[str, Any] = field(default_factory=dict)
    findings: list[Finding] = field(default_factory=list)
    workspace_head: WorkspaceHead | None = None
    timestamp: str = field(default_factory=utc_now_iso8601)
    contract_version: str = CONTRACT_VERSION
    kernel_version: str = __version__

    @property
    def status(self) -> ResponseStatus:
        return status_for_exit_code(self.exit_code)

    def to_dict(self) -> dict[str, Any]:
        return {
            "contract_version": self.contract_version,
            "kernel_version": self.kernel_version,
            "command": self.command,
            "status": self.status,
            "exit_code": int(self.exit_code),
            "timestamp": self.timestamp,
            "workspace_head": self.workspace_head.to_dict() if self.workspace_head else None,
            "data": self.data,
            "findings": [f.to_dict() for f in self.findings],
        }

    def render_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)

    def render_text(self) -> str:
        lines = [
            f"[{self.status.upper()}] architect-kernel {self.command} (exit={int(self.exit_code)})"
        ]
        if self.workspace_head is not None:
            lines.append(
                f"  head: {self.workspace_head.current_revision} "
                f"(state_version={self.workspace_head.state_version})"
            )
        for finding in self.findings:
            lines.append(
                f"  - [{finding.severity}] {finding.code} ({finding.contract_ref}) "
                f"{finding.artifact_ref}: {finding.message}"
            )
        return "\n".join(lines)
