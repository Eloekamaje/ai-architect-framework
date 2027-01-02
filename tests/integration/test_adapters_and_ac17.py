"""Integration and acceptance tests for MVP-0C thin host adapters & AC17 (C1-01..C1-03)."""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import shutil
import stat
import subprocess
import sys

import pytest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
CLAUDE_INSTALL = REPO_ROOT / "adapters/claude-code/install.sh"
COPILOT_INSTALL = REPO_ROOT / "adapters/copilot-cli/install.sh"
SIM_WORKSPACE = REPO_ROOT / "workspaces/examples/sim-12-01-wealth"
MANUAL_PROFILE = REPO_ROOT / "profiles/examples/synthetic-manual/profile.yaml"

CANONICAL_SKILLS = (
    "frame-mandate",
    "compare-options",
    "challenge-and-recommend",
    "handover-and-resume",
    "trace-system-flows",
    "scope-investigation",
)


def _kernel_bin() -> str:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    return str(exe) if exe.is_file() else ""


def _run_kernel(*args: str) -> subprocess.CompletedProcess[str]:
    exe = _kernel_bin()
    cmd = [exe, *args] if exe else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def _run_adapter(script: pathlib.Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", str(script), *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )


def _snapshot_hashes(root: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for fname in sorted(filenames):
            fpath = pathlib.Path(dirpath) / fname
            rel = fpath.relative_to(root).as_posix()
            out[rel] = hashlib.sha256(fpath.read_bytes()).hexdigest()
    return out


def test_claude_code_adapter_install_verify_drift_and_lossless_uninstall(
    tmp_path: pathlib.Path,
) -> None:
    """C1-01: Claude Code install, SHA-256 verify, drift detection, and lossless --uninstall."""
    ws = tmp_path / "mandate_claude"
    shutil.copytree(SIM_WORKSPACE, ws)
    before_hashes = _snapshot_hashes(ws)

    # Install with recommended C3 settings (AWS pack must NOT be installed by default).
    proc_install = _run_adapter(
        CLAUDE_INSTALL, "--target", str(ws), "--with-settings"
    )
    assert proc_install.returncode == 0, proc_install.stderr
    install_data = json.loads(proc_install.stdout)
    assert install_data["status"] == "installed"
    assert install_data["adapter_id"] == "claude-code"
    assert install_data["skills_count"] == len(CANONICAL_SKILLS)
    assert install_data["with_aws"] is False

    # Canonical skills projected under .claude/skills/ and REV-R14.3 policy links resolve.
    for slug in CANONICAL_SKILLS:
        assert (ws / ".claude/skills" / slug / "SKILL.md").is_file()
    assert (ws / ".claude/settings.json").is_file()
    assert (ws / "framework/policies/adaptive-interaction-policy.md").is_file()
    assert (ws / "framework/policies/expert-discovery-policy.md").is_file()
    assert not (ws / "providers/aws").exists()
    assert not (ws / "evals").exists()
    assert not (ws / "docs").exists()

    # SHA-256 parity verification passes.
    proc_verify = _run_adapter(CLAUDE_INSTALL, "--target", str(ws), "--verify")
    assert proc_verify.returncode == 0, proc_verify.stderr
    assert json.loads(proc_verify.stdout)["skills_verified"] == len(CANONICAL_SKILLS)

    # Drift detection: modifying an installed skill fails --verify with exit 3.
    target_skill = ws / ".claude/skills/frame-mandate/SKILL.md"
    orig_bytes = target_skill.read_bytes()
    os.chmod(target_skill, stat.S_IRUSR | stat.S_IWUSR)
    target_skill.write_bytes(orig_bytes + b"\n# unauthorized drift\n")
    proc_drift = _run_adapter(CLAUDE_INSTALL, "--target", str(ws), "--verify")
    assert proc_drift.returncode == 3
    assert "SHA-256 drift detected" in proc_drift.stderr
    target_skill.write_bytes(orig_bytes)
    os.chmod(target_skill, stat.S_IRUSR)

    # Lossless --uninstall + architect-kernel validate (exit 0).
    uninstall_args = [
        "--target",
        str(ws),
        "--uninstall",
        "--validate-workspace",
        "--profile",
        str(MANUAL_PROFILE),
    ]
    if _kernel_bin():
        uninstall_args.extend(["--kernel-bin", _kernel_bin()])
    proc_uninstall = _run_adapter(CLAUDE_INSTALL, *uninstall_args)
    assert proc_uninstall.returncode == 0, proc_uninstall.stderr
    assert not (ws / ".claude").exists()
    assert not (ws / "framework").exists()
    assert _snapshot_hashes(ws) == before_hashes


@pytest.mark.parametrize("skills_root", [".agents/skills", ".github/skills"])
@pytest.mark.parametrize("mode", ["copy", "symlink"])
def test_copilot_cli_adapter_both_roots_modes_and_lossless_uninstall(
    tmp_path: pathlib.Path,
    skills_root: str,
    mode: str,
) -> None:
    """C1-02: Copilot CLI supports .agents/skills & .github/skills in copy/symlink modes."""
    ws = tmp_path / f"mandate_copilot_{skills_root.replace('/', '_')}_{mode}"
    shutil.copytree(SIM_WORKSPACE, ws)
    before_hashes = _snapshot_hashes(ws)

    proc_install = _run_adapter(
        COPILOT_INSTALL,
        "--target",
        str(ws),
        "--skills-root",
        skills_root,
        "--mode",
        mode,
        "--with-profile",
        "--with-aws",
    )
    assert proc_install.returncode == 0, proc_install.stderr
    install_data = json.loads(proc_install.stdout)
    assert install_data["adapter_id"] == "copilot-cli"
    assert install_data["skills_root"] == skills_root
    assert install_data["skills_count"] == len(CANONICAL_SKILLS)
    assert install_data["with_aws"] is True

    for slug in CANONICAL_SKILLS:
        skill_dir = ws / skills_root / slug
        assert (skill_dir / "SKILL.md").is_file()
        assert skill_dir.is_symlink() is (mode == "symlink")

    # Optional AWS pack projected only because --with-aws was explicitly requested.
    assert (ws / "providers/aws/manifest.json").is_file()
    parent_dir = skills_root.split("/")[0]
    cli_profile = json.loads(
        (ws / parent_dir / "copilot-cli-profile.json").read_text(encoding="utf-8")
    )
    assert cli_profile["recommended_cli_posture"]["allow_all_tools"] is False
    assert "allowed-tools" in cli_profile["allowed_tools_non_blocking_warning"]

    proc_verify = _run_adapter(
        COPILOT_INSTALL,
        "--target",
        str(ws),
        "--skills-root",
        skills_root,
        "--verify",
    )
    assert proc_verify.returncode == 0, proc_verify.stderr

    uninstall_args = [
        "--target",
        str(ws),
        "--skills-root",
        skills_root,
        "--uninstall",
        "--validate-workspace",
        "--profile",
        str(MANUAL_PROFILE),
    ]
    if _kernel_bin():
        uninstall_args.extend(["--kernel-bin", _kernel_bin()])
    proc_uninstall = _run_adapter(COPILOT_INSTALL, *uninstall_args)
    assert proc_uninstall.returncode == 0, proc_uninstall.stderr
    assert not (ws / parent_dir).exists()
    assert not (ws / "framework").exists()
    assert not (ws / "providers").exists()
    assert _snapshot_hashes(ws) == before_hashes


@pytest.mark.parametrize(
    ("first_host", "second_host"),
    [
        ("claude-code", "copilot-cli"),
        ("copilot-cli", "claude-code"),
    ],
)
def test_ac17_bidirectional_cross_host_resume_and_manual_continuity(
    tmp_path: pathlib.Path,
    first_host: str,
    second_host: str,
) -> None:
    """C1-03 / AC17: Bidirectional Claude <-> Copilot <-> Manual resume without history."""
    host_scripts = {
        "claude-code": CLAUDE_INSTALL,
        "copilot-cli": COPILOT_INSTALL,
    }

    # --- Phase 1: Host 1 installs adapter, publishes R1 transactionally, generates H01 ---
    ws1 = tmp_path / f"ac17_{first_host}_to_{second_host}_h1"
    ws1.mkdir()
    shutil.copy2(SIM_WORKSPACE / "mandate.yaml", ws1 / "mandate.yaml")
    stage_r1 = tmp_path / f"stage_r1_{first_host}"
    shutil.copytree(SIM_WORKSPACE / "revisions/R1", stage_r1)

    assert _run_adapter(host_scripts[first_host], "--target", str(ws1)).returncode == 0
    assert _run_adapter(host_scripts[first_host], "--target", str(ws1), "--verify").returncode == 0

    proc_pub = _run_kernel(
        "propose-revision",
        "--workspace",
        str(ws1),
        "--parent",
        "NONE",
        "--expected-state-version",
        "0",
        "--input",
        str(stage_r1),
    )
    assert proc_pub.returncode == 0, proc_pub.stderr

    proc_h01 = _run_kernel(
        "handover",
        "--workspace",
        str(ws1),
        "--profile",
        str(MANUAL_PROFILE),
        "--generate",
    )
    assert proc_h01.returncode == 0, proc_h01.stderr
    assert (ws1 / "handover/H01_handover.md").is_file()

    # Cleanly remove Host 1 adapter before handing off workspace.
    uninstall_1 = [
        "--target",
        str(ws1),
        "--uninstall",
        "--validate-workspace",
        "--profile",
        str(MANUAL_PROFILE),
    ]
    if _kernel_bin():
        uninstall_1.extend(["--kernel-bin", _kernel_bin()])
    assert _run_adapter(host_scripts[first_host], *uninstall_1).returncode == 0

    # --- Phase 2: Fresh workspace on Host 2 (zero conversation history, zero Host 1 files) ---
    ws2 = tmp_path / f"ac17_{first_host}_to_{second_host}_h2"
    shutil.copytree(ws1, ws2)
    assert not (ws2 / ".claude").exists()
    assert not (ws2 / ".agents").exists()

    assert _run_adapter(host_scripts[second_host], "--target", str(ws2)).returncode == 0
    assert _run_adapter(host_scripts[second_host], "--target", str(ws2), "--verify").returncode == 0

    # Verify H01 integrity & reduced-access enforcement (AC17-core + AC20).
    # On SIM-12-01, handover --verify returns exit 3 because reduced-access gaps exist
    # (redacted unauthorized artifact + expired EX-17), while leaking zero restricted refs.
    proc_verify_h01 = _run_kernel(
        "handover",
        "--workspace",
        str(ws2),
        "--profile",
        str(MANUAL_PROFILE),
        "--verify",
    )
    assert proc_verify_h01.returncode == 3, proc_verify_h01.stderr
    assert "EV-RESTRICTED-01" not in proc_verify_h01.stdout
    assert "EV-RESTRICTED-01" not in proc_verify_h01.stderr
    h01_verify_payload = json.loads(proc_verify_h01.stdout)
    assert h01_verify_payload["data"]["reduced_access_gaps_present"] is True
    assert h01_verify_payload["data"]["redacted_unauthorized_count"] == 1
    h01_codes = {f["code"] for f in h01_verify_payload["findings"]}
    assert "EV_AUTHORIZATION_BLOCKED_REDACTED" in h01_codes
    assert "EV_TEMPORAL_EXPIRED" in h01_codes

    proc_reduced = _run_kernel(
        "check-access",
        "--workspace",
        str(ws2),
        "--profile",
        str(MANUAL_PROFILE),
        "--actor",
        "synthetic-reduced-reviewer",
        "--usage",
        "resume",
        "--destination",
        "local-offline-workspace",
        "--as-of",
        "2026-12-20T12:00:00-05:00",
    )
    assert proc_reduced.returncode == 3
    # AC17-core: unauthorized redacted artifact must never leak in stdout or stderr.
    assert "EV-RESTRICTED-01" not in proc_reduced.stdout
    assert "EV-RESTRICTED-01" not in proc_reduced.stderr
    reduced_payload = json.loads(proc_reduced.stdout)
    codes = {f["code"] for f in reduced_payload["findings"]}
    assert "EV_TEMPORAL_EXPIRED" in codes

    # Cleanly remove Host 2 adapter.
    uninstall_2 = [
        "--target",
        str(ws2),
        "--uninstall",
        "--validate-workspace",
        "--profile",
        str(MANUAL_PROFILE),
    ]
    if _kernel_bin():
        uninstall_2.extend(["--kernel-bin", _kernel_bin()])
    assert _run_adapter(host_scripts[second_host], *uninstall_2).returncode == 0

    # --- Phase 3: Manual continuity (K20/L20) with ZERO host adapters installed ---
    assert not (ws2 / ".claude").exists()
    assert not (ws2 / ".agents").exists()
    assert not (ws2 / ".github").exists()

    proc_val = _run_kernel(
        "validate", "--workspace", str(ws2), "--profile", str(MANUAL_PROFILE)
    )
    assert proc_val.returncode == 0, proc_val.stderr

    proc_eval = _run_kernel(
        "evaluate",
        "--workspace",
        str(ws2),
        "--as-of",
        "2026-12-20T10:00:00-05:00",
    )
    assert proc_eval.returncode == 0, proc_eval.stderr
    eval_data = json.loads(proc_eval.stdout)["data"]
    by_variant = {v["variant_id"]: v for v in eval_data["variants"]}
    assert by_variant["B"]["exception_rate_pct"] == "90.00"


def test_adapter_refuses_clobber_settings_and_protects_mandate_on_tampered_state(
    tmp_path: pathlib.Path,
) -> None:
    """Fail-closed safety: never clobber existing settings.json or delete mandate files."""
    ws = tmp_path / "mandate_safety"
    shutil.copytree(SIM_WORKSPACE, ws)
    (ws / ".claude").mkdir()
    existing_settings = ws / ".claude/settings.json"
    existing_settings.write_text('{"custom": true}\n', encoding="utf-8")

    # Without --force, --with-settings must fail closed BEFORE creating any skill copies.
    proc_refuse = _run_adapter(
        CLAUDE_INSTALL, "--target", str(ws), "--with-settings"
    )
    assert proc_refuse.returncode != 0
    assert json.loads(existing_settings.read_text(encoding="utf-8")) == {"custom": True}
    assert not (ws / ".claude/skills").exists()
    assert not (ws / "framework").exists()

    # Install normally without --with-settings (keeping existing user settings.json intact).
    assert _run_adapter(CLAUDE_INSTALL, "--target", str(ws)).returncode == 0

    # Tamper adapter state to inject protected mandate.yaml -> --uninstall must fail closed.
    state_file = ws / ".claude/.architect-framework-adapter.json"
    state = json.loads(state_file.read_text(encoding="utf-8"))
    state["installed_paths"].append("mandate.yaml")
    state_file.write_text(json.dumps(state), encoding="utf-8")

    proc_tampered = _run_adapter(CLAUDE_INSTALL, "--target", str(ws), "--uninstall")
    assert proc_tampered.returncode != 0
    assert "protected mandate artifact" in proc_tampered.stderr
    assert (ws / "mandate.yaml").is_file()


def test_adapters_contain_zero_duplicated_skills_and_valid_c3_configs() -> None:
    """ADR-004: Zero SKILL.md files duplicated under adapters/; C3 JSON configs valid."""
    adapters_root = REPO_ROOT / "adapters"
    assert list(adapters_root.rglob("SKILL.md")) == []

    claude_cfg = json.loads(
        (adapters_root / "claude-code/settings.recommended.json").read_text(encoding="utf-8")
    )
    assert "WebFetch" in claude_cfg["permissions"]["deny"]
    assert "WebSearch" in claude_cfg["permissions"]["deny"]

    copilot_cfg = json.loads(
        (adapters_root / "copilot-cli/cli-profile.recommended.json").read_text(encoding="utf-8")
    )
    assert copilot_cfg["recommended_cli_posture"]["allow_all_tools"] is False
    assert "web_fetch" in copilot_cfg["recommended_cli_posture"]["denied_tool_patterns"]
