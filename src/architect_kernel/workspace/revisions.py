"""Transactional multi-file revision publisher (ADR-002 · TR26 · AC01 · AC10)."""

from __future__ import annotations

import contextlib
import fcntl
import hashlib
import json
import os
import pathlib
import shutil
import uuid
from collections.abc import Iterator
from typing import Any

import yaml

from architect_kernel.audit.logger import (
    AuditUnavailableError,
    append_audit_event,
    ensure_audit_writable,
)
from architect_kernel.contract import (
    CliResponse,
    ExitCode,
    Finding,
    WorkspaceHead,
    utc_now_iso8601,
)
from architect_kernel.schemas import validate_against_schema


def sha256_file(path: pathlib.Path) -> str:
    """Compute hex SHA-256 of a regular file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(data: bytes) -> str:
    """Compute hex SHA-256 of raw bytes."""
    return hashlib.sha256(data).hexdigest()


def _fsync_dir(dir_path: pathlib.Path) -> None:
    fd = os.open(str(dir_path), os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _fsync_file(file_path: pathlib.Path) -> None:
    with file_path.open("rb") as handle:
        os.fsync(handle.fileno())


@contextlib.contextmanager
def acquire_publish_lock(workspace: pathlib.Path) -> Iterator[pathlib.Path]:
    """Acquire exclusive advisory local lock at .locks/publish.lock (ADR-002)."""
    locks_dir = workspace / ".locks"
    locks_dir.mkdir(parents=True, exist_ok=True)
    lock_file = locks_dir / "publish.lock"
    with lock_file.open("a+", encoding="utf-8") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield lock_file
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _next_revision_id(current_revision: str | None) -> str:
    if current_revision is None:
        return "R1"
    if current_revision.startswith("R") and current_revision[1:].isdigit():
        return f"R{int(current_revision[1:]) + 1}"
    raise ValueError(f"Unsupported revision identifier: {current_revision!r}")


def _decisions_snapshot_sha256(workspace: pathlib.Path) -> str:
    decisions_file = workspace / "decisions.jsonl"
    if decisions_file.is_file():
        return sha256_file(decisions_file)
    return sha256_bytes(b"")


def _read_mandate_id(workspace: pathlib.Path) -> str:
    mandate_file = workspace / "mandate.yaml"
    if mandate_file.is_file():
        raw = yaml.safe_load(mandate_file.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            mandate_id = raw.get("mandate_id")
            if isinstance(mandate_id, str):
                return mandate_id
    return "UNKNOWN-MANDATE"


def propose_revision(
    workspace: pathlib.Path,
    *,
    parent: str,
    expected_state_version: int,
    input_dir: pathlib.Path,
    actor: str = "architect-kernel",
) -> CliResponse:
    """Execute the 6-step transactional publication protocol (ADR-002 §2 · TR26 · AC01)."""
    if not workspace.is_dir() or not input_dir.is_dir():
        return CliResponse(
            command="propose-revision",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="WORKSPACE_OR_INPUT_MISSING",
                    severity="blocking",
                    contract_ref="ADR-002/B3-01",
                    artifact_ref=str(workspace if not workspace.is_dir() else input_dir),
                    message="Workspace directory or staged input directory does not exist.",
                )
            ],
        )

    input_files = sorted(p for p in input_dir.rglob("*") if p.is_file())
    if not input_files:
        return CliResponse(
            command="propose-revision",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="EMPTY_STAGED_INPUT",
                    severity="blocking",
                    contract_ref="ADR-002/B3-01",
                    artifact_ref=str(input_dir),
                    message="Staged input directory contains no files to publish.",
                )
            ],
        )

    audit_path = workspace / "audit.jsonl"

    # Step 1 (AC10): Pre-check audit.jsonl availability BEFORE any workspace mutation
    try:
        ensure_audit_writable(audit_path)
    except AuditUnavailableError as exc:
        return CliResponse(
            command="propose-revision",
            exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
            data={},
            findings=[exc.finding],
        )

    tx_id = f"tx-{uuid.uuid4().hex[:12]}"
    revisions_dir = workspace / "revisions"
    staging_parent = revisions_dir / ".staging"
    proposals_dir = workspace / "proposals"

    # Step 2: Acquire local exclusive lock
    with acquire_publish_lock(workspace):
        head_file = workspace / "HEAD.json"
        current_rev: str | None = None
        current_state_version = 0
        previous_head_sha256: str | None = None

        if head_file.is_file():
            try:
                head_raw = json.loads(head_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                return CliResponse(
                    command="propose-revision",
                    exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
                    data={},
                    findings=[
                        Finding(
                            code="HEAD_CORRUPTED",
                            severity="fatal",
                            contract_ref="ADR-002/AC01",
                            artifact_ref="HEAD.json",
                            message=f"HEAD.json is unreadable JSON: {exc}",
                        )
                    ],
                )
            head_findings = validate_against_schema(head_raw, "head", "HEAD.json")
            if head_findings or not isinstance(head_raw, dict):
                return CliResponse(
                    command="propose-revision",
                    exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
                    data={},
                    findings=head_findings,
                )
            current_rev = str(head_raw["current_revision"])
            current_state_version = int(head_raw["state_version"])
            previous_head_sha256 = sha256_file(head_file)

        # Step 3 (TR26 / AC01): Compare-And-Swap check against HEAD.json
        expected_parent_norm: str | None = None if parent.upper() == "NONE" else parent
        if expected_parent_norm != current_rev or expected_state_version != current_state_version:
            proposal_id = f"proposal-{tx_id}"
            proposal_target = proposals_dir / proposal_id
            proposals_dir.mkdir(parents=True, exist_ok=True)
            shutil.copytree(input_dir, proposal_target)
            try:
                append_audit_event(
                    audit_path,
                    event_type="tx_conflict",
                    command="propose-revision",
                    actor=actor,
                    artifact_ref=f"proposals/{proposal_id}",
                    outcome="conflict",
                    details={
                        "tx_id": tx_id,
                        "expected_parent": parent,
                        "actual_parent": current_rev,
                        "expected_state_version": expected_state_version,
                        "actual_state_version": current_state_version,
                    },
                )
            except AuditUnavailableError as exc:
                return CliResponse(
                    command="propose-revision",
                    exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
                    data={},
                    findings=[exc.finding],
                )

            cur_head = (
                WorkspaceHead(
                    current_revision=current_rev,
                    state_version=current_state_version,
                    manifest_sha256=str(head_raw["manifest_sha256"])
                    if head_file.is_file()
                    else None,
                )
                if current_rev is not None
                else None
            )
            return CliResponse(
                command="propose-revision",
                exit_code=ExitCode.CONCURRENCY_CONFLICT,
                workspace_head=cur_head,
                data={
                    "tx_id": tx_id,
                    "proposal_path": f"proposals/{proposal_id}",
                    "actual_parent": current_rev,
                    "actual_state_version": current_state_version,
                },
                findings=[
                    Finding(
                        code="TR26_CONCURRENCY_CONFLICT",
                        severity="blocking",
                        contract_ref="I01/TR26/AC01",
                        artifact_ref=f"proposals/{proposal_id}",
                        message=(
                            f"CAS mismatch on HEAD.json (expected {parent}/v"
                            f"{expected_state_version}, actual {current_rev}/v"
                            f"{current_state_version}); isolated in proposals/{proposal_id}."
                        ),
                    )
                ],
            )

        # Step 4: Log tx_intent (fsync) + build sealed staging dir + atomic rename to revisions/R*
        new_rev = _next_revision_id(current_rev)
        new_state_version = current_state_version + 1
        target_rev_dir = revisions_dir / new_rev
        if target_rev_dir.exists():
            return CliResponse(
                command="propose-revision",
                exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
                data={"tx_id": tx_id, "conflicting_dir": f"revisions/{new_rev}"},
                findings=[
                    Finding(
                        code="INCOMPLETE_UNCOMMITTED_REVISION",
                        severity="fatal",
                        contract_ref="ADR-002/AC01",
                        artifact_ref=f"revisions/{new_rev}",
                        message=(
                            f"Uncommitted directory revisions/{new_rev} already exists; "
                            "run `recover --quarantine` before publishing."
                        ),
                    )
                ],
            )

        try:
            intent_rec = append_audit_event(
                audit_path,
                event_type="tx_intent",
                command="propose-revision",
                actor=actor,
                artifact_ref=f"revisions/{new_rev}",
                outcome="pending",
                details={"tx_id": tx_id, "parent_revision": current_rev},
            )
        except AuditUnavailableError as exc:
            return CliResponse(
                command="propose-revision",
                exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
                data={},
                findings=[exc.finding],
            )

        staging_dir = staging_parent / tx_id
        staging_dir.mkdir(parents=True, exist_ok=False)
        file_hashes: dict[str, str] = {}
        for src in input_files:
            rel = src.relative_to(input_dir).as_posix()
            if rel == "revision_manifest.json":
                continue
            dst = staging_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            _fsync_file(dst)
            file_hashes[rel] = sha256_file(dst)

        now_ts = utc_now_iso8601()
        manifest_obj: dict[str, Any] = {
            "mandate_id": _read_mandate_id(workspace),
            "revision_id": new_rev,
            "parent_revision": current_rev,
            "state_version": new_state_version,
            "tx_id": tx_id,
            "created_at": now_ts,
            "decisions_snapshot_sha256": _decisions_snapshot_sha256(workspace),
            "files": file_hashes,
        }
        manifest_path = staging_dir / "revision_manifest.json"
        manifest_path.write_text(
            json.dumps(manifest_obj, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        _fsync_file(manifest_path)
        _fsync_dir(staging_dir)
        manifest_sha = sha256_file(manifest_path)

        revisions_dir.mkdir(parents=True, exist_ok=True)
        os.replace(staging_dir, target_rev_dir)
        _fsync_dir(revisions_dir)

        # Step 5: Atomic pointer flip of HEAD.json via os.replace + fsync
        head_obj: dict[str, Any] = {
            "current_revision": new_rev,
            "state_version": new_state_version,
            "manifest_sha256": manifest_sha,
            "published_at": now_ts,
            "tx_id": tx_id,
            "audit_intent_id": str(intent_rec["event_id"]),
            "previous_head_sha256": previous_head_sha256,
        }
        tmp_head = workspace / f"HEAD.json.tmp.{tx_id}"
        tmp_head.write_text(
            json.dumps(head_obj, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        _fsync_file(tmp_head)
        os.replace(tmp_head, head_file)
        _fsync_dir(workspace)

        # Step 6: Commit audit ack (fsync)
        try:
            append_audit_event(
                audit_path,
                event_type="tx_committed",
                command="propose-revision",
                actor=actor,
                artifact_ref=f"revisions/{new_rev}",
                outcome="committed",
                details={
                    "tx_id": tx_id,
                    "manifest_sha256": manifest_sha,
                    "state_version": new_state_version,
                },
            )
        except AuditUnavailableError as exc:
            return CliResponse(
                command="propose-revision",
                exit_code=ExitCode.AUDIT_OR_INTEGRITY_FAILURE,
                workspace_head=WorkspaceHead(
                    current_revision=new_rev,
                    state_version=new_state_version,
                    manifest_sha256=manifest_sha,
                ),
                data={"tx_id": tx_id},
                findings=[exc.finding],
            )

        return CliResponse(
            command="propose-revision",
            exit_code=ExitCode.OK,
            workspace_head=WorkspaceHead(
                current_revision=new_rev,
                state_version=new_state_version,
                manifest_sha256=manifest_sha,
            ),
            data={
                "tx_id": tx_id,
                "published_revision": new_rev,
                "state_version": new_state_version,
                "manifest_sha256": manifest_sha,
                "files_count": len(file_hashes),
            },
            findings=[],
        )
