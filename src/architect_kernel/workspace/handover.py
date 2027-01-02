"""Formal H01 handover generator & verifier (B3-01 · AC17-core · ADR-002)."""

from __future__ import annotations

import pathlib

from architect_kernel.contract import CliResponse, ExitCode, Finding, utc_now_iso8601
from architect_kernel.rules.access import check_access
from architect_kernel.workspace.revisions import sha256_file
from architect_kernel.workspace.validator import validate_workspace_full


def handle_handover(
    workspace: pathlib.Path,
    profile_path: pathlib.Path,
    *,
    generate: bool = False,
) -> CliResponse:
    """Generate or verify formal H01_handover.md without inheriting privileges (AC17-core)."""
    val_resp = validate_workspace_full(workspace, profile_path=profile_path)
    if val_resp.exit_code != ExitCode.OK:
        return CliResponse(
            command="handover",
            exit_code=val_resp.exit_code,
            workspace_head=val_resp.workspace_head,
            data={"mode": "generate" if generate else "verify"},
            findings=val_resp.findings,
        )

    head = val_resp.workspace_head
    active_rev = head.current_revision if head is not None else "R1"
    rev_dir = workspace / "revisions" / active_rev

    if generate:
        handover_dir = workspace / "handover"
        handover_dir.mkdir(parents=True, exist_ok=True)
        h01_path = handover_dir / "H01_handover.md"
        file_lines: list[str] = []
        if rev_dir.is_dir():
            for f in sorted(p for p in rev_dir.iterdir() if p.is_file()):
                file_lines.append(f"- `{f.name}`: `{sha256_file(f)}`")
        now_ts = utc_now_iso8601()
        content = (
            "---\n"
            'template_id: "H01"\n'
            'status: "proposed"\n'
            'handover_acceptance_status: "pending"\n'
            f'source_revision_id: "{active_rev}"\n'
            f"source_state_version: {head.state_version if head else 1}\n"
            f'head_manifest_sha256: "{(head.manifest_sha256 if head else None) or "unsealed"}"\n'
            f'created_at_iso8601_tz: "{now_ts}"\n'
            "---\n\n"
            f"# H01 · Contrat de relève ({active_rev})\n\n"
            "Aucun historique conversationnel, secret ni délégation implicite transféré.\n\n"
            "## Empreintes SHA-256 vérifiables\n"
            + "\n".join(file_lines)
            + "\n"
        )
        h01_path.write_text(content, encoding="utf-8")
        return CliResponse(
            command="handover",
            exit_code=ExitCode.OK,
            workspace_head=head,
            data={
                "mode": "generate",
                "handover_path": "handover/H01_handover.md",
                "handover_sha256": sha256_file(h01_path),
            },
            findings=[],
        )

    # Verify mode: locate canonical handover/H01_handover.md (fallback to legacy revisions/<rev>/)
    canonical_h01 = workspace / "handover" / "H01_handover.md"
    legacy_h01 = rev_dir / "H01_handover.md"
    candidates = [canonical_h01, legacy_h01]
    h01_found = next((p for p in candidates if p.is_file()), None)
    if h01_found is None:
        return CliResponse(
            command="handover",
            exit_code=ExitCode.POLICY_OR_INVARIANT_BLOCKED,
            workspace_head=head,
            data={"mode": "verify"},
            findings=[
                Finding(
                    code="H01_HANDOVER_MISSING",
                    severity="blocking",
                    contract_ref="I11/AC17-core",
                    artifact_ref="handover/H01_handover.md",
                    message="Formal handover contract H01_handover.md is missing.",
                )
            ],
        )

    extra_findings: list[Finding] = []
    if canonical_h01.is_file() and legacy_h01.is_file():
        extra_findings.append(
            Finding(
                code="DUPLICATE_H01_IN_REVISION",
                severity="warning",
                contract_ref="I11/ADR-002",
                artifact_ref=f"revisions/{active_rev}/H01_handover.md",
                message=(
                    "Both handover/H01_handover.md (canonical) and "
                    f"revisions/{active_rev}/H01_handover.md exist; remove duplicate in revision."
                ),
            )
        )

    # Also re-check 5D access & reduced-access gaps at current timestamp (AC17-core)
    access_resp = check_access(
        workspace,
        profile_path,
        actor="incoming-architect",
        usage="resume",
        destination="local",
        as_of=utc_now_iso8601(),
    )
    return CliResponse(
        command="handover",
        exit_code=access_resp.exit_code,
        workspace_head=head,
        data={
            "mode": "verify",
            "handover_path": h01_found.relative_to(workspace).as_posix(),
            "reduced_access_gaps_present": access_resp.data.get(
                "reduced_access_gaps_present", False
            ),
            "redacted_unauthorized_count": access_resp.data.get("redacted_unauthorized_count", 0),
        },
        findings=[*extra_findings, *access_resp.findings],
    )
