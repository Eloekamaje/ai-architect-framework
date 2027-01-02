"""Crash recovery & quarantine engine (B3-01 · ADR-002 §3 · AC01)."""

from __future__ import annotations

import json
import pathlib
import shutil
from typing import Any

from architect_kernel.audit.logger import (
    AuditUnavailableError,
    append_audit_event,
    ensure_audit_writable,
)
from architect_kernel.contract import CliResponse, ExitCode, Finding, WorkspaceHead
from architect_kernel.workspace.revisions import acquire_publish_lock, sha256_file


def _find_orphans(workspace: pathlib.Path) -> tuple[list[pathlib.Path], WorkspaceHead | None, str]:
    """Identify orphan .staging/ entries and uncommitted revisions not reachable from HEAD.json."""
    head_file = workspace / "HEAD.json"
    reachable: set[str] = set()
    head: WorkspaceHead | None = None
    head_tx_id = ""

    if head_file.is_file():
        head_raw = json.loads(head_file.read_text(encoding="utf-8"))
        head_rev = str(head_raw["current_revision"])
        cur: str | None = head_rev
        head_tx_id = str(head_raw.get("tx_id") or "")
        head = WorkspaceHead(
            current_revision=head_rev,
            state_version=int(head_raw["state_version"]),
            manifest_sha256=str(head_raw["manifest_sha256"]),
        )
        while cur is not None and cur not in reachable:
            reachable.add(cur)
            m_path = workspace / "revisions" / cur / "revision_manifest.json"
            if not m_path.is_file():
                break
            m_raw = json.loads(m_path.read_text(encoding="utf-8"))
            p_val = m_raw.get("parent_revision")
            cur = str(p_val) if isinstance(p_val, str) else None

    orphans: list[pathlib.Path] = []
    rev_root = workspace / "revisions"
    if rev_root.is_dir():
        for entry in sorted(rev_root.iterdir()):
            if not entry.is_dir():
                continue
            if entry.name == ".staging":
                orphans.extend(sorted(entry.iterdir()))
            elif head_file.is_file() and entry.name not in reachable:
                orphans.append(entry)

    return orphans, head, head_tx_id


def _head_missing_commit_ack(workspace: pathlib.Path, head_tx_id: str) -> bool:
    if not head_tx_id:
        return False
    audit_path = workspace / "audit.jsonl"
    if not audit_path.is_file():
        return False
    has_intent = False
    has_ack = False
    for raw_line in audit_path.read_text(encoding="utf-8").splitlines():
        stripped = raw_line.strip()
        if not stripped:
            continue
        try:
            ev = json.loads(stripped)
        except json.JSONDecodeError:
            continue
        details = ev.get("details")
        if isinstance(details, dict) and details.get("tx_id") == head_tx_id:
            if ev.get("event_type") == "tx_intent":
                has_intent = True
            elif ev.get("event_type") in ("tx_committed", "tx_reconciled"):
                has_ack = True
    return has_intent and not has_ack


def recover_workspace(
    workspace: pathlib.Path,
    *,
    quarantine: bool = False,
    actor: str = "architect-kernel",
) -> CliResponse:
    """Inspect or quarantine incomplete revisions and reconcile missing commit acks (ADR-002)."""
    if not workspace.is_dir():
        return CliResponse(
            command="recover",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="WORKSPACE_NOT_FOUND",
                    severity="blocking",
                    contract_ref="ADR-002/B3-01",
                    artifact_ref=str(workspace),
                    message=f"Workspace directory not found: {workspace}",
                )
            ],
        )

    orphans, head, head_tx_id = _find_orphans(workspace)
    missing_ack = _head_missing_commit_ack(workspace, head_tx_id)

    if not quarantine:
        findings: list[Finding] = []
        for item in orphans:
            rel = item.relative_to(workspace).as_posix()
            findings.append(
                Finding(
                    code="INCOMPLETE_UNCOMMITTED_REVISION",
                    severity="fatal",
                    contract_ref="ADR-002/AC01",
                    artifact_ref=rel,
                    message=f"Orphan incomplete revision detected: {rel}",
                )
            )
        if missing_ack:
            findings.append(
                Finding(
                    code="AUDIT_COMMIT_ACK_MISSING",
                    severity="fatal",
                    contract_ref="ADR-002/AC10",
                    artifact_ref="audit.jsonl",
                    message=f"Committed HEAD tx_id '{head_tx_id}' is missing tx_committed ack.",
                )
            )
        return CliResponse(
            command="recover",
            exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE if findings else ExitCode.OK,
            workspace_head=head,
            data={
                "mode": "inspect",
                "orphans": [p.relative_to(workspace).as_posix() for p in orphans],
                "missing_commit_ack": missing_ack,
            },
            findings=findings,
        )

    # Quarantine & reconciliation mode (requires writable audit.jsonl per AC10)
    audit_path = workspace / "audit.jsonl"
    try:
        ensure_audit_writable(audit_path)
    except AuditUnavailableError as exc:
        return CliResponse(
            command="recover",
            exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
            workspace_head=head,
            data={},
            findings=[exc.finding],
        )

    quarantined: list[str] = []
    reconciled = False
    with acquire_publish_lock(workspace):
        proposals_dir = workspace / "proposals"
        for item in orphans:
            if not item.exists():
                continue
            proposals_dir.mkdir(parents=True, exist_ok=True)
            q_name = f"quarantine-{item.name}"
            q_dst = proposals_dir / q_name
            counter = 1
            while q_dst.exists():
                q_dst = proposals_dir / f"{q_name}-{counter}"
                counter += 1
            shutil.move(str(item), str(q_dst))
            rel_dst = q_dst.relative_to(workspace).as_posix()
            quarantined.append(rel_dst)
            append_audit_event(
                audit_path,
                event_type="tx_quarantined",
                command="recover",
                actor=actor,
                artifact_ref=rel_dst,
                outcome="quarantined",
                details={"source": item.name, "quarantine_path": rel_dst},
            )

        if missing_ack and head is not None:
            manifest_path = (
                workspace / "revisions" / head.current_revision / "revision_manifest.json"
            )
            if manifest_path.is_file() and sha256_file(manifest_path) == head.manifest_sha256:
                append_audit_event(
                    audit_path,
                    event_type="tx_reconciled",
                    command="recover",
                    actor=actor,
                    artifact_ref=f"revisions/{head.current_revision}",
                    outcome="reconciled",
                    details={
                        "tx_id": head_tx_id,
                        "manifest_sha256": head.manifest_sha256,
                        "note": "Reconciled post-HEAD-flip crash at current timestamp.",
                    },
                )
                reconciled = True

    data: dict[str, Any] = {
        "mode": "quarantine",
        "quarantined_paths": quarantined,
        "reconciled_commit_ack": reconciled,
    }
    return CliResponse(
        command="recover",
        exit_code=ExitCode.OK,
        workspace_head=head,
        data=data,
        findings=[],
    )
