"""Acceptance tests for AC17-core (reduced-access existence/title redaction)."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

from architect_kernel.contract import ExitCode

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def test_ac17_core_denied_redacted_artifact_never_leaks_ref_or_title_in_stdout() -> None:
    proc = _run_cli(
        "--format",
        "json",
        "check-access",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
        "--profile",
        "profiles/examples/synthetic-manual/profile.yaml",
        "--actor",
        "reduced-access-incoming-architect",
        "--usage",
        "resume",
        "--destination",
        "local",
        "--as-of",
        "2026-12-20T10:30:00-05:00",
    )
    assert proc.returncode == int(ExitCode.POLICY_OR_INVARIANT_BLOCKED)
    # Neither the restricted evidence_ref nor its protected subject/scope may leak in stdout
    assert "EV-RESTRICTED-01" not in proc.stdout
    assert "restricted_audit_scope" not in proc.stdout
    assert "Piece restreinte de test" not in proc.stdout

    payload = json.loads(proc.stdout)
    assert payload["data"]["redacted_unauthorized_count"] == 1
    assert payload["data"]["reduced_access_gaps_present"] is True
    assert any(
        f["code"] == "EV_AUTHORIZATION_BLOCKED_REDACTED" and f["artifact_ref"] == "REDACTED"
        for f in payload["findings"]
    )
