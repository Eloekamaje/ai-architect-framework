"""End-to-end MVP-0B qualification under synthetic-manual via external CLI subprocesses (B3-02)."""

from __future__ import annotations

import json
import pathlib
import shutil
import subprocess
import sys

from architect_kernel.contract import ExitCode
from architect_kernel.schemas import validate_against_schema

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
MANUAL_PROFILE = REPO_ROOT / "profiles/examples/synthetic-manual/profile.yaml"


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def _assert_envelope(proc: subprocess.CompletedProcess[str]) -> dict[str, object]:
    payload = json.loads(proc.stdout)
    assert isinstance(payload, dict)
    assert validate_against_schema(payload, "cli_response_v1", "stdout") == []
    assert payload["exit_code"] == proc.returncode
    return payload


def test_e2e_mvp0b_full_lifecycle_all_8_cli_subcommands(tmp_path: pathlib.Path) -> None:
    ws = tmp_path / "e2e_mandate"
    ws.mkdir()
    shutil.copy2(
        REPO_ROOT / "workspaces/examples/sim-12-01-wealth/mandate.yaml",
        ws / "mandate.yaml",
    )
    stage_r1 = tmp_path / "stage_r1"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth/revisions/R1", stage_r1)

    # 1. propose-revision: publish sealed R1 atomically with HEAD.json + audit.jsonl
    p1 = _run_cli(
        "--format",
        "json",
        "propose-revision",
        "--workspace",
        str(ws),
        "--parent",
        "NONE",
        "--expected-state-version",
        "0",
        "--input",
        str(stage_r1),
    )
    assert p1.returncode == int(ExitCode.OK), p1.stdout
    _assert_envelope(p1)

    # 2. validate: verify sealed R1 + SHA-256 chain + synthetic-manual profile
    p2 = _run_cli(
        "--format",
        "json",
        "validate",
        "--workspace",
        str(ws),
        "--profile",
        str(MANUAL_PROFILE),
    )
    assert p2.returncode == int(ExitCode.OK), p2.stdout
    _assert_envelope(p2)

    # 3. evaluate: deterministic Decimal G08 evaluation (AC13)
    p3 = _run_cli("--format", "json", "evaluate", "--workspace", str(ws))
    assert p3.returncode == int(ExitCode.OK), p3.stdout
    _assert_envelope(p3)

    # 4. prepare-blind-pack + 5. check-neutrality (AC05)
    blind_out = tmp_path / "blind_pack"
    p4 = _run_cli(
        "--format",
        "json",
        "prepare-blind-pack",
        "--workspace",
        str(ws),
        "--output",
        str(blind_out),
    )
    assert p4.returncode == int(ExitCode.OK), p4.stdout
    _assert_envelope(p4)

    p5 = _run_cli("--format", "json", "check-neutrality", "--pack", str(blind_out))
    assert p5.returncode == int(ExitCode.OK), p5.stdout
    _assert_envelope(p5)

    # 6. check-access: verify AC17-core redaction on restricted artifact (exit 3, zero leak)
    p6 = _run_cli(
        "--format",
        "json",
        "check-access",
        "--workspace",
        str(ws),
        "--profile",
        str(MANUAL_PROFILE),
        "--actor",
        "incoming-architect",
        "--usage",
        "resume",
        "--destination",
        "local",
        "--as-of",
        "2026-12-20T10:30:00-05:00",
    )
    assert p6.returncode == int(ExitCode.POLICY_OR_INVARIANT_BLOCKED)
    assert "EV-RESTRICTED-01" not in p6.stdout
    _assert_envelope(p6)

    # 7. handover --generate + --verify
    p7a = _run_cli(
        "--format",
        "json",
        "handover",
        "--workspace",
        str(ws),
        "--profile",
        str(MANUAL_PROFILE),
        "--generate",
    )
    assert p7a.returncode == int(ExitCode.OK), p7a.stdout
    _assert_envelope(p7a)
    assert (ws / "handover/H01_handover.md").is_file()

    p7b = _run_cli(
        "--format",
        "json",
        "handover",
        "--workspace",
        str(ws),
        "--profile",
        str(MANUAL_PROFILE),
        "--verify",
    )
    assert p7b.returncode == int(ExitCode.POLICY_OR_INVARIANT_BLOCKED)
    assert "EV-RESTRICTED-01" not in p7b.stdout
    _assert_envelope(p7b)

    # 8. recover --inspect on clean workspace returns exit 0
    p8 = _run_cli("--format", "json", "recover", "--workspace", str(ws), "--inspect")
    assert p8.returncode == int(ExitCode.OK), p8.stdout
    _assert_envelope(p8)
