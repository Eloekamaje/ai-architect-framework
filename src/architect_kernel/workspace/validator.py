"""Workspace integrity, tamper detection & orphan-revision validator (ADR-002 · AC01)."""

from __future__ import annotations

import json
import pathlib
from typing import Any

import yaml

from architect_kernel.contract import CliResponse, ExitCode, Finding, WorkspaceHead
from architect_kernel.rules.decisions import validate_decisions_file
from architect_kernel.schemas import load_evidence_csv_as_records, validate_against_schema
from architect_kernel.workspace.revisions import sha256_file


def _collect_reachable_revisions(
    workspace: pathlib.Path,
    head_rev: str,
    findings: list[Finding],
) -> tuple[set[str], bool]:
    """Walk parent_revision chain from HEAD.json and verify every file SHA-256."""
    reachable: set[str] = set()
    integrity_failed = False
    cur: str | None = head_rev
    visited: set[str] = set()

    while cur is not None:
        if cur in visited:
            integrity_failed = True
            findings.append(
                Finding(
                    code="REVISION_CHAIN_CYCLE",
                    severity="fatal",
                    contract_ref="ADR-002/AC01",
                    artifact_ref=f"revisions/{cur}",
                    message=f"Cycle detected in parent_revision chain at {cur}.",
                )
            )
            break
        visited.add(cur)
        rev_dir = workspace / "revisions" / cur
        manifest_path = rev_dir / "revision_manifest.json"
        if not manifest_path.is_file():
            integrity_failed = True
            findings.append(
                Finding(
                    code="REVISION_MANIFEST_MISSING",
                    severity="fatal",
                    contract_ref="ADR-002/AC01",
                    artifact_ref=f"revisions/{cur}/revision_manifest.json",
                    message=f"Missing revision_manifest.json for reachable revision {cur}.",
                )
            )
            break

        try:
            manifest_raw = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            integrity_failed = True
            findings.append(
                Finding(
                    code="REVISION_MANIFEST_CORRUPTED",
                    severity="fatal",
                    contract_ref="ADR-002/AC01",
                    artifact_ref=f"revisions/{cur}/revision_manifest.json",
                    message=f"Invalid JSON in revision_manifest.json: {exc}",
                )
            )
            break

        m_findings = validate_against_schema(
            manifest_raw, "revision_manifest", f"revisions/{cur}/revision_manifest.json"
        )
        if m_findings or not isinstance(manifest_raw, dict):
            integrity_failed = True
            findings.extend(m_findings)
            break

        reachable.add(cur)
        files_map = manifest_raw.get("files", {})
        if isinstance(files_map, dict):
            for rel, expected_sha in files_map.items():
                file_path = rev_dir / str(rel)
                if not file_path.is_file():
                    integrity_failed = True
                    findings.append(
                        Finding(
                            code="REVISION_TAMPER_DETECTED",
                            severity="fatal",
                            contract_ref="ADR-002/AC01",
                            artifact_ref=f"revisions/{cur}/{rel}",
                            message=f"Sealed file missing from published revision {cur}: {rel}",
                        )
                    )
                else:
                    actual_sha = sha256_file(file_path)
                    if actual_sha != str(expected_sha):
                        integrity_failed = True
                        findings.append(
                            Finding(
                                code="REVISION_TAMPER_DETECTED",
                                severity="fatal",
                                contract_ref="ADR-002/AC01",
                                artifact_ref=f"revisions/{cur}/{rel}",
                                message=(
                                    f"SHA-256 mismatch on published file revisions/{cur}/{rel}: "
                                    f"expected {expected_sha}, got {actual_sha}."
                                ),
                            )
                        )

        parent_val = manifest_raw.get("parent_revision")
        cur = str(parent_val) if isinstance(parent_val, str) else None

    return reachable, integrity_failed


def _check_audit_commit_acks(
    workspace: pathlib.Path,
    head_tx_id: str,
    findings: list[Finding],
) -> bool:
    """Detect tx_intent without tx_committed/tx_reconciled/tx_conflict/tx_quarantined."""
    audit_path = workspace / "audit.jsonl"
    if not audit_path.is_file():
        return False

    intents: set[str] = set()
    resolved: set[str] = set()
    for raw_line in audit_path.read_text(encoding="utf-8").splitlines():
        stripped = raw_line.strip()
        if not stripped:
            continue
        try:
            ev = json.loads(stripped)
        except json.JSONDecodeError:
            continue
        if not isinstance(ev, dict):
            continue
        details = ev.get("details")
        tx = str(details.get("tx_id")) if isinstance(details, dict) and details.get("tx_id") else ""
        if not tx:
            continue
        ev_type = str(ev.get("event_type") or "")
        if ev_type == "tx_intent":
            intents.add(tx)
        elif ev_type in ("tx_committed", "tx_reconciled", "tx_conflict", "tx_quarantined"):
            resolved.add(tx)

    missing_acks = intents - resolved
    if head_tx_id in missing_acks:
        findings.append(
            Finding(
                code="AUDIT_COMMIT_ACK_MISSING",
                severity="fatal",
                contract_ref="ADR-002/AC10",
                artifact_ref="audit.jsonl",
                message=(
                    f"HEAD.json tx_id '{head_tx_id}' has tx_intent in audit.jsonl without "
                    "tx_committed or tx_reconciled; run `recover --quarantine` to reconcile."
                ),
            )
        )
        return True
    return False


def validate_workspace_full(
    workspace: pathlib.Path,
    profile_path: pathlib.Path | None = None,
) -> CliResponse:
    """Validate mandate schemas, sealed revision SHA-256 chain, orphans & decisions."""
    findings: list[Finding] = []
    checked_artifacts: list[str] = []
    workspace_head: WorkspaceHead | None = None
    integrity_failure = False
    decision_policy_blocked = False

    if not workspace.is_dir():
        return CliResponse(
            command="validate",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={"checked_artifacts": checked_artifacts},
            findings=[
                Finding(
                    code="WORKSPACE_NOT_FOUND",
                    severity="blocking",
                    contract_ref="ADR-002/B1-03",
                    artifact_ref=str(workspace),
                    message=f"Mandate workspace directory does not exist: {workspace}",
                )
            ],
        )

    # 1. Validate mandate.yaml
    mandate_file = workspace / "mandate.yaml"
    mandate_data: dict[str, Any] | None = None
    if not mandate_file.is_file():
        findings.append(
            Finding(
                code="MISSING_MANDATE_YAML",
                severity="blocking",
                contract_ref="ADR-002/B1-02",
                artifact_ref="mandate.yaml",
                message="Mandatory mandate.yaml file is missing in workspace.",
            )
        )
    else:
        try:
            loaded = yaml.safe_load(mandate_file.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            findings.append(
                Finding(
                    code="YAML_SYNTAX_ERROR",
                    severity="blocking",
                    contract_ref="ADR-007/B1-02",
                    artifact_ref="mandate.yaml",
                    message=f"Invalid YAML syntax in mandate.yaml: {exc}",
                )
            )
        else:
            checked_artifacts.append("mandate.yaml")
            schema_findings = validate_against_schema(loaded, "mandate", "mandate.yaml")
            findings.extend(schema_findings)
            if not schema_findings and isinstance(loaded, dict):
                mandate_data = loaded

    # 2. Validate HEAD.json + sealed SHA-256 chain + orphan staging/uncommitted revisions
    head_file = workspace / "HEAD.json"
    active_revision: str | None = (
        str(mandate_data["current_revision_id"]) if mandate_data is not None else None
    )
    if head_file.is_file():
        try:
            head_raw = json.loads(head_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            integrity_failure = True
            findings.append(
                Finding(
                    code="JSON_SYNTAX_ERROR",
                    severity="fatal",
                    contract_ref="ADR-002/HEAD",
                    artifact_ref="HEAD.json",
                    message=f"Invalid JSON syntax in HEAD.json: {exc}",
                )
            )
        else:
            checked_artifacts.append("HEAD.json")
            head_findings = validate_against_schema(head_raw, "head", "HEAD.json")
            findings.extend(head_findings)
            if not head_findings and isinstance(head_raw, dict):
                active_revision = str(head_raw["current_revision"])
                workspace_head = WorkspaceHead(
                    current_revision=active_revision,
                    state_version=int(head_raw["state_version"]),
                    manifest_sha256=str(head_raw["manifest_sha256"]),
                )
                manifest_file = workspace / "revisions" / active_revision / "revision_manifest.json"
                if not manifest_file.is_file():
                    integrity_failure = True
                    findings.append(
                        Finding(
                            code="REVISION_MANIFEST_MISSING",
                            severity="fatal",
                            contract_ref="ADR-002/AC01",
                            artifact_ref=f"revisions/{active_revision}/revision_manifest.json",
                            message=(
                                "HEAD.json points to a revision without revision_manifest.json."
                            ),
                        )
                    )
                else:
                    actual_hash = sha256_file(manifest_file)
                    if actual_hash != head_raw["manifest_sha256"]:
                        integrity_failure = True
                        findings.append(
                            Finding(
                                code="REVISION_TAMPER_DETECTED",
                                severity="fatal",
                                contract_ref="ADR-002/AC01",
                                artifact_ref=f"revisions/{active_revision}/revision_manifest.json",
                                message=(
                                    f"HEAD.manifest_sha256 mismatch: expected "
                                    f"{head_raw['manifest_sha256']}, got {actual_hash}."
                                ),
                            )
                        )
                    reachable, chain_failed = _collect_reachable_revisions(
                        workspace, active_revision, findings
                    )
                    if chain_failed:
                        integrity_failure = True

                    # Detect orphan uncommitted revisions or leftover .staging dirs
                    rev_root = workspace / "revisions"
                    if rev_root.is_dir():
                        for entry in sorted(rev_root.iterdir()):
                            if not entry.is_dir():
                                continue
                            if entry.name == ".staging":
                                for stg in sorted(entry.iterdir()):
                                    integrity_failure = True
                                    findings.append(
                                        Finding(
                                            code="INCOMPLETE_UNCOMMITTED_REVISION",
                                            severity="fatal",
                                            contract_ref="ADR-002/AC01",
                                            artifact_ref=f"revisions/.staging/{stg.name}",
                                            message=(
                                                f"Orphan staging dir revisions/.staging/{stg.name} "
                                                "detected after incomplete publication."
                                            ),
                                        )
                                    )
                            elif entry.name not in reachable:
                                integrity_failure = True
                                findings.append(
                                    Finding(
                                        code="INCOMPLETE_UNCOMMITTED_REVISION",
                                        severity="fatal",
                                        contract_ref="ADR-002/AC01",
                                        artifact_ref=f"revisions/{entry.name}",
                                        message=(
                                            f"Uncommitted revision revisions/{entry.name} is not "
                                            "reachable from HEAD.json."
                                        ),
                                    )
                                )

                    if _check_audit_commit_acks(workspace, str(head_raw["tx_id"]), findings):
                        integrity_failure = True
    elif mandate_data is not None and active_revision is not None:
        workspace_head = WorkspaceHead(
            current_revision=active_revision,
            state_version=int(mandate_data["state_version"]),
            manifest_sha256=None,
        )

    # 3. Validate 5D evidence.csv in active revision if present
    if active_revision is not None:
        evidence_csv = workspace / "revisions" / active_revision / "evidence.csv"
        if evidence_csv.is_file():
            checked_artifacts.append(f"revisions/{active_revision}/evidence.csv")
            for idx, record in enumerate(load_evidence_csv_as_records(evidence_csv), start=2):
                ref = record.get("evidence_ref") or f"row-{idx}"
                findings.extend(
                    validate_against_schema(
                        record,
                        "evidence",
                        f"revisions/{active_revision}/evidence.csv:{ref}",
                    )
                )

    # 4. Validate optional decisions.jsonl (TR24 / AC09)
    decisions_file = workspace / "decisions.jsonl"
    if decisions_file.is_file():
        checked_artifacts.append("decisions.jsonl")
        dec_code, dec_findings = validate_decisions_file(decisions_file)
        findings.extend(dec_findings)
        if dec_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED:
            decision_policy_blocked = True

    # 5. Validate optional profile.yaml
    if profile_path is not None:
        if not profile_path.is_file():
            findings.append(
                Finding(
                    code="PROFILE_NOT_FOUND",
                    severity="blocking",
                    contract_ref="R06/B1-02",
                    artifact_ref=str(profile_path),
                    message=f"Profile file not found: {profile_path}",
                )
            )
        else:
            try:
                prof_raw = yaml.safe_load(profile_path.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                findings.append(
                    Finding(
                        code="YAML_SYNTAX_ERROR",
                        severity="blocking",
                        contract_ref="R06/B1-02",
                        artifact_ref=str(profile_path),
                        message=f"Invalid YAML syntax in profile: {exc}",
                    )
                )
            else:
                checked_artifacts.append(str(profile_path))
                findings.extend(validate_against_schema(prof_raw, "profile", str(profile_path)))

    if integrity_failure:
        exit_code = ExitCode.AUDIT_OR_INTEGRITY_FAILURE
    elif decision_policy_blocked:
        exit_code = ExitCode.POLICY_OR_INVARIANT_BLOCKED
    elif findings:
        exit_code = ExitCode.USAGE_OR_SCHEMA_ERROR
    else:
        exit_code = ExitCode.OK

    return CliResponse(
        command="validate",
        exit_code=exit_code,
        workspace_head=workspace_head,
        data={"checked_artifacts": checked_artifacts, "findings_count": len(findings)},
        findings=findings,
    )
