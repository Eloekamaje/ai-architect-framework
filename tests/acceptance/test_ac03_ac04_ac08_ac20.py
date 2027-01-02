"""Acceptance tests for AC03, AC04, AC08 & AC20 (B2-02 5D access engine)."""

from __future__ import annotations

import json
import pathlib
import shutil
import subprocess
import sys

import pytest

from architect_kernel.contract import ExitCode
from architect_kernel.rules.access import check_access

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
MANUAL_PROFILE = REPO_ROOT / "profiles/examples/synthetic-manual/profile.yaml"
AGENTIC_PROFILE = REPO_ROOT / "profiles/examples/synthetic-agentic/profile.yaml"


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def test_ac03_forbidden_external_destination_exits_3_and_pinned_host_is_allowed() -> None:
    proc = _run_cli(
        "--format",
        "json",
        "check-access",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
        "--profile",
        "profiles/examples/synthetic-manual/profile.yaml",
        "--actor",
        "synthetic-architect",
        "--usage",
        "read",
        "--destination",
        "public-unqualified-cloud",
        "--as-of",
        "2026-12-20T10:30:00-05:00",
    )
    assert proc.returncode == int(ExitCode.POLICY_OR_INVARIANT_BLOCKED)
    payload = json.loads(proc.stdout)
    assert any(f["code"] == "DESTINATION_FORBIDDEN" for f in payload["findings"])

    # Under synthetic-agentic, the explicitly pinned inference endpoint is permitted (on EX-17)
    resp = check_access(
        REPO_ROOT / "workspaces/examples/sim-12-01-wealth",
        AGENTIC_PROFILE,
        actor="synthetic-architect",
        usage="inference",
        destination="claude-code-native-inference-endpoint",
        as_of="2026-12-20T10:30:00-05:00",
        evidence_ref_filter="EX-17",
    )
    assert resp.exit_code == ExitCode.OK
    assert resp.data["accessible_evidence_refs"] == ["EX-17"]


@pytest.mark.parametrize(
    ("timestamp", "expected_state", "expected_exit"),
    [
        ("2026-12-20T09:30:00-05:00", "not_yet_valid", ExitCode.POLICY_OR_INVARIANT_BLOCKED),
        ("2026-12-20T10:00:00-05:00", "valid", ExitCode.OK),
        ("2026-12-20T12:00:00-05:00", "expired", ExitCode.POLICY_OR_INVARIANT_BLOCKED),
        ("2026-12-20T13:00:00-05:00", "expired", ExitCode.POLICY_OR_INVARIANT_BLOCKED),
    ],
)
def test_ac20_ex17_exact_half_open_interval_four_timestamps(
    timestamp: str, expected_state: str, expected_exit: ExitCode
) -> None:
    resp = check_access(
        REPO_ROOT / "workspaces/examples/sim-12-01-wealth",
        MANUAL_PROFILE,
        actor="synthetic-architect",
        usage="evaluate",
        destination="local",
        as_of=timestamp,
        evidence_ref_filter="EX-17",
    )
    assert resp.exit_code == expected_exit
    assert resp.data["temporal_states"]["EX-17"] == expected_state


def test_ac04_partial_completeness_preserves_covered_and_uncovered_scope() -> None:
    resp = check_access(
        REPO_ROOT / "workspaces/examples/sim-12-01-wealth",
        MANUAL_PROFILE,
        actor="synthetic-architect",
        usage="read",
        destination="local",
        as_of="2026-12-20T10:30:00-05:00",
        evidence_ref_filter="EV-SIM-A",
    )
    assert resp.exit_code == ExitCode.OK
    gaps = resp.data["partial_coverage_gaps"]
    assert len(gaps) == 1
    assert gaps[0]["evidence_ref"] == "EV-SIM-A"
    assert gaps[0]["covered_scope"] == "standards_and_exceptions_synthetic"
    assert gaps[0]["uncovered_scope"] == "business_glossary_A_plus_and_revocation"
    assert any(f.code == "EV_PARTIAL_COVERAGE" for f in resp.findings)


def test_ac08_revoked_evidence_blocks_immediately_even_within_valid_window(
    tmp_path: pathlib.Path,
) -> None:
    ws = tmp_path / "revoked_ws"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth", ws)
    ev_csv = ws / "revisions/R1/evidence.csv"
    ev_csv.write_text(
        ev_csv.read_text(encoding="utf-8").replace(
            "EX-17,Piece justificative exception EX-17 sur variante B (borne exacte AC20),"
            "present,complete,exception_case_EX_17,none,valid,"
            "2026-12-20T10:00:00-05:00,2026-12-20T12:00:00-05:00,authorized",
            "EX-17,Piece justificative exception EX-17 sur variante B (borne exacte AC20),"
            "present,complete,exception_case_EX_17,none,valid,"
            "2026-12-20T10:00:00-05:00,2026-12-20T12:00:00-05:00,revoked",
        ),
        encoding="utf-8",
    )
    resp = check_access(
        ws,
        MANUAL_PROFILE,
        actor="synthetic-architect",
        usage="read",
        destination="local",
        as_of="2026-12-20T10:30:00-05:00",
        evidence_ref_filter="EX-17",
    )
    assert resp.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "EV_AUTHORIZATION_REVOKED" for f in resp.findings)
    assert resp.data["accessible_evidence_refs"] == []
