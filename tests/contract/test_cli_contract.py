"""Black-box subprocess contract tests for CLI Contract v1.0 (ADR-007 · B1-03)."""

from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

import pytest

from architect_kernel.contract import ExitCode
from architect_kernel.schemas import validate_against_schema

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    """Invoke architect-kernel as an external black-box subprocess."""
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(
        cmd,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )


def _assert_valid_json_envelope(proc: subprocess.CompletedProcess[str]) -> dict[str, object]:
    payload = json.loads(proc.stdout)
    assert isinstance(payload, dict)
    findings = validate_against_schema(payload, "cli_response_v1", "stdout")
    assert findings == [], f"CLI stdout violated cli_response_v1.schema.json: {findings}"
    assert payload["exit_code"] == proc.returncode
    return payload


def test_validate_real_sim1201_workspace_and_synthetic_manual_profile_exits_0() -> None:
    proc = _run_cli(
        "--format",
        "json",
        "--contract-version",
        "1",
        "validate",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
        "--profile",
        "profiles/examples/synthetic-manual/profile.yaml",
    )
    assert proc.returncode == int(ExitCode.OK), proc.stderr
    payload = _assert_valid_json_envelope(proc)
    assert payload["command"] == "validate"
    assert payload["status"] == "ok"
    assert payload["findings"] == []


def test_validate_text_format_renders_human_summary_and_exits_0() -> None:
    proc = _run_cli(
        "--format",
        "text",
        "validate",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
    )
    assert proc.returncode == int(ExitCode.OK)
    assert "[OK] architect-kernel validate (exit=0)" in proc.stdout


def test_unsupported_contract_version_exits_2_with_valid_json_envelope() -> None:
    proc = _run_cli(
        "--format",
        "json",
        "--contract-version",
        "2",
        "validate",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
    )
    assert proc.returncode == int(ExitCode.USAGE_OR_SCHEMA_ERROR)
    payload = _assert_valid_json_envelope(proc)
    assert payload["status"] == "error"
    assert any(
        f["code"] == "UNSUPPORTED_CONTRACT_VERSION"
        for f in payload["findings"]  # type: ignore[attr-defined]
    )


def test_missing_required_cli_argument_exits_2_with_json_on_stdout_and_diag_on_stderr() -> None:
    proc = _run_cli("--format", "json", "validate")
    assert proc.returncode == int(ExitCode.USAGE_OR_SCHEMA_ERROR)
    payload = _assert_valid_json_envelope(proc)
    assert payload["command"] == "cli"
    assert proc.stderr.strip() != ""


def test_validate_rejects_schema_violation_and_ambiguous_ok_decision_with_exit_2(
    tmp_path: pathlib.Path,
) -> None:
    ws = tmp_path / "mandate"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth", ws)
    (ws / "decisions.jsonl").write_text(
        json.dumps(
            {
                "decision_id": "DEC-BAD",
                "mandate_id": "SIM-12-01",
                "revision_id": "R1",
                "act_5l": "L22",
                "status": "approved",
                "actor_id": "synthetic-architecture-authority",
                "scope": "Pilot launch",
                "decision_statement": "OK",
                "decided_at": "2026-12-20T12:00:00-05:00",
            }
        )
        + "\n",
        encoding="utf-8",
    )
    proc = _run_cli("--format", "json", "validate", "--workspace", str(ws))
    assert proc.returncode == int(ExitCode.USAGE_OR_SCHEMA_ERROR)
    payload = _assert_valid_json_envelope(proc)
    assert payload["status"] == "error"
    assert payload["findings"]


def test_validate_detects_tampered_head_manifest_sha256_with_exit_5(
    tmp_path: pathlib.Path,
) -> None:
    ws = tmp_path / "mandate"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth", ws)
    manifest_file = ws / "revisions/R1/revision_manifest.json"
    manifest_file.write_text(
        json.dumps(
            {
                "mandate_id": "SIM-12-01",
                "revision_id": "R1",
                "parent_revision": None,
                "state_version": 1,
                "tx_id": "tx-0001",
                "created_at": "2026-12-20T12:00:00-05:00",
                "decisions_snapshot_sha256": "0" * 64,
                "files": {"G01_framing.md": "1" * 64},
            }
        ),
        encoding="utf-8",
    )
    real_hash = hashlib.sha256(manifest_file.read_bytes()).hexdigest()
    tampered_hash = "f" * 64 if real_hash != "f" * 64 else "0" * 64
    (ws / "HEAD.json").write_text(
        json.dumps(
            {
                "current_revision": "R1",
                "state_version": 1,
                "manifest_sha256": tampered_hash,
                "published_at": "2026-12-20T12:00:00-05:00",
                "tx_id": "tx-0001",
                "audit_intent_id": "aud-0001",
                "previous_head_sha256": None,
            }
        ),
        encoding="utf-8",
    )
    proc = _run_cli("--format", "json", "validate", "--workspace", str(ws))
    assert proc.returncode == int(ExitCode.AUDIT_OR_INTEGRITY_FAILURE)
    payload = _assert_valid_json_envelope(proc)
    assert any(
        f["code"] == "REVISION_TAMPER_DETECTED"
        for f in payload["findings"]  # type: ignore[attr-defined]
    )


def test_check_access_rejects_timezone_less_as_of_timestamp_with_exit_2() -> None:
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
        "local",
        "--as-of",
        "2026-12-20T12:00:00",
    )
    assert proc.returncode == int(ExitCode.USAGE_OR_SCHEMA_ERROR)
    payload = _assert_valid_json_envelope(proc)
    assert any(
        f["code"] == "INVALID_ISO8601_TIMESTAMP"
        for f in payload["findings"]  # type: ignore[attr-defined]
    )


@pytest.mark.parametrize(
    ("subcommand", "extra_args"),
    [
        ("evaluate", ["--workspace", "workspaces/examples/sim-12-01-wealth"]),
        (
            "check-access",
            [
                "--workspace",
                "workspaces/examples/sim-12-01-wealth",
                "--profile",
                "profiles/examples/synthetic-manual/profile.yaml",
                "--actor",
                "synthetic-architect",
                "--usage",
                "read",
                "--destination",
                "local",
                "--as-of",
                "2026-12-20T11:00:00-05:00",
            ],
        ),
        (
            "prepare-blind-pack",
            [
                "--workspace",
                "workspaces/examples/sim-12-01-wealth",
                "--output",
                "/tmp/unused-blind-pack",
            ],
        ),
        ("check-neutrality", ["--pack", "evals/fixtures/blind/sim-12-01-wealth"]),
        (
            "propose-revision",
            [
                "--workspace",
                "workspaces/examples/sim-12-01-wealth",
                "--parent",
                "R1",
                "--expected-state-version",
                "1",
                "--input",
                "/tmp/unused-stage",
            ],
        ),
        (
            "handover",
            [
                "--workspace",
                "workspaces/examples/sim-12-01-wealth",
                "--profile",
                "profiles/examples/synthetic-manual/profile.yaml",
                "--verify",
            ],
        ),
        ("recover", ["--workspace", "workspaces/examples/sim-12-01-wealth", "--inspect"]),
    ],
)
def test_all_remaining_adr007_subcommands_are_registered_and_emit_valid_envelope(
    subcommand: str, extra_args: list[str]
) -> None:
    proc = _run_cli("--format", "json", subcommand, *extra_args)
    assert proc.returncode == int(ExitCode.USAGE_OR_SCHEMA_ERROR)
    payload = _assert_valid_json_envelope(proc)
    assert payload["command"] == subcommand
    assert any(
        f["code"] == "SUBCOMMAND_DEFERRED_TO_B2_B3"
        for f in payload["findings"]  # type: ignore[attr-defined]
    )
