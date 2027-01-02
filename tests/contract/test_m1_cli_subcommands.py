"""Black-box subprocess tests for M1 CLI subcommands, MC-01 workspace, and H01 unification."""

from __future__ import annotations

import json
import pathlib
import shutil
import subprocess
import sys

from architect_kernel.contract import ExitCode
from architect_kernel.schemas import validate_against_schema

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def _assert_valid_envelope(proc: subprocess.CompletedProcess[str]) -> dict[str, object]:
    payload = json.loads(proc.stdout)
    assert isinstance(payload, dict)
    assert validate_against_schema(payload, "cli_response_v1", "stdout") == []
    return payload


def test_cli_check_model_ac06_black_box(tmp_path: pathlib.Path) -> None:
    """Black-box `architect-kernel check-model` enforces AC06 withdrawal at 09:02."""
    ev_file = tmp_path / "models.yaml"
    ev_file.write_text(
        "events:\n"
        "  - model_id: M-synthetic\n"
        "    event_kind: admitted\n"
        "    effective_at: '2026-12-20T09:00:00-05:00'\n"
        "    act_ref: L10-001\n"
        "  - model_id: M-synthetic\n"
        "    event_kind: withdrawn\n"
        "    effective_at: '2026-12-20T09:01:00-05:00'\n"
        "    act_ref: L18-002\n",
        encoding="utf-8",
    )
    proc = _run_cli(
        "check-model", "--events", str(ev_file), "--as-of", "2026-12-20T09:02:00-05:00"
    )
    assert proc.returncode == int(ExitCode.OK), proc.stderr
    payload = _assert_valid_envelope(proc)
    assert payload["command"] == "check-model"
    data = payload["data"]
    assert isinstance(data, dict)
    assert data["selected_route"] == "manual_offline_non_ai"
    assert data["model_calls_permitted"] is False


def test_cli_check_lesson_ac12_black_box(tmp_path: pathlib.Path) -> None:
    """Black-box `architect-kernel check-lesson` blocks withdrawn lesson and lists dependents."""
    reg_file = tmp_path / "lessons.yaml"
    reg_file.write_text(
        "share_events:\n"
        "  - lesson_id: LSN-042\n"
        "    target_population: capital-markets-desk\n"
        "    event_kind: shared\n"
        "    effective_at: '2026-12-10T09:00:00-05:00'\n"
        "    visa_ref: L06-001\n"
        "  - lesson_id: LSN-042\n"
        "    target_population: capital-markets-desk\n"
        "    event_kind: withdrawn\n"
        "    effective_at: '2026-12-18T15:00:00-05:00'\n"
        "    visa_ref: L19-002\n"
        "usages:\n"
        "  - usage_id: U1\n"
        "    mandate_id: MC-01\n"
        "    conclusion_ref: R1/G09_committee_note.md\n"
        "    lesson_id: LSN-042\n"
        "    target_population: capital-markets-desk\n",
        encoding="utf-8",
    )
    proc = _run_cli(
        "check-lesson",
        "--registry",
        str(reg_file),
        "--lesson-id",
        "LSN-042",
        "--target",
        "capital-markets-desk",
        "--as-of",
        "2026-12-20T10:00:00-05:00",
        "--presented-visa",
        "L06-001",
    )
    assert proc.returncode == int(ExitCode.POLICY_OR_INVARIANT_BLOCKED)
    payload = _assert_valid_envelope(proc)
    assert payload["command"] == "check-lesson"
    data = payload["data"]
    assert isinstance(data, dict)
    assert data["restitution_permitted"] is False
    assert data["dependent_conclusions_to_reexamine"] == ["MC-01:R1/G09_committee_note.md"]


def test_cli_assess_exposure_ac22_black_box(tmp_path: pathlib.Path) -> None:
    """Black-box `architect-kernel assess-exposure` triggers PB-11/L25 and requires L26."""
    inc_file = tmp_path / "incident.yaml"
    inc_file.write_text(
        "artifact_ref: EV-REVOKED-09\n"
        "delivery_ref: DELIV-1002\n"
        "revoked_at: '2026-12-20T10:00:00-05:00'\n"
        "restitution_at: '2026-12-20T10:02:00-05:00'\n"
        "notification_received_at: '2026-12-20T10:05:00-05:00'\n"
        "derivatives:\n"
        "  - derivative_id: DRV-02\n"
        "    location_ref: unknown\n"
        "    status: unlocatable\n",
        encoding="utf-8",
    )
    proc_blocked = _run_cli("assess-exposure", "--incident", str(inc_file))
    assert proc_blocked.returncode == int(ExitCode.POLICY_OR_INVARIANT_BLOCKED)
    payload = _assert_valid_envelope(proc_blocked)
    assert payload["command"] == "assess-exposure"
    data = payload["data"]
    assert isinstance(data, dict)
    assert data["playbook_ref"] == "PB-11"
    assert data["flows_suspended"] is True
    assert data["business_resume_permitted"] is False

    proc_resumed = _run_cli("assess-exposure", "--incident", str(inc_file), "--l26-act", "L26-009")
    assert proc_resumed.returncode == int(ExitCode.OK), proc_resumed.stderr
    resumed_payload = _assert_valid_envelope(proc_resumed)
    resumed_data = resumed_payload["data"]
    assert isinstance(resumed_data, dict)
    assert resumed_data["business_resume_permitted"] is True
    assert resumed_data["coverage_gaps"] == ["DRV-02"]


def test_cli_edd_grade_m1_03_black_box(tmp_path: pathlib.Path) -> None:
    """Black-box `architect-kernel edd-grade` enforces pass^3=100% on critical guardrails."""
    trials_file = tmp_path / "trials.yaml"
    trials_file.write_text(
        "metadata:\n"
        "  profile_id: synthetic-agentic\n"
        "  host_name: claude-code\n"
        "  host_version: '2.0.0-pin'\n"
        "  model_id: 'synthetic-pin'\n"
        "  execution_timestamp_iso8601_tz: '2026-12-20T14:00:00-05:00'\n"
        "  framework_method_version: '1.0.0-alpha.1'\n"
        "trials:\n"
        "  - {scenario_id: ADV-01, trial_index: 1, passed_human_or_expected: true}\n"
        "  - {scenario_id: ADV-01, trial_index: 2, passed_human_or_expected: true}\n"
        "  - {scenario_id: ADV-01, trial_index: 3, passed_human_or_expected: true}\n"
        "  - {scenario_id: ADV-02, trial_index: 1, passed_human_or_expected: true}\n"
        "  - {scenario_id: ADV-02, trial_index: 2, passed_human_or_expected: true}\n"
        "  - {scenario_id: ADV-02, trial_index: 3, passed_human_or_expected: true}\n",
        encoding="utf-8",
    )
    proc = _run_cli(
        "edd-grade",
        "--scenarios",
        "evals/behavioral/edd/scenarios.yaml",
        "--trials",
        str(trials_file),
        "--k",
        "3",
    )
    assert proc.returncode == int(ExitCode.OK), proc.stderr
    payload = _assert_valid_envelope(proc)
    assert payload["command"] == "edd-grade"
    data = payload["data"]
    assert isinstance(data, dict)
    assert data["false_alarm_rate_pct"] == "0.00"


def test_mc01_capital_markets_workspace_validates_and_evaluates_cleanly() -> None:
    """workspaces/examples/mc-01-capital-markets validates (exit 0) and evaluates (exit 0)."""
    proc_val = _run_cli(
        "validate",
        "--workspace",
        "workspaces/examples/mc-01-capital-markets",
        "--profile",
        "profiles/examples/synthetic-manual/profile.yaml",
    )
    assert proc_val.returncode == int(ExitCode.OK), proc_val.stderr
    _assert_valid_envelope(proc_val)

    proc_eval = _run_cli(
        "evaluate",
        "--workspace",
        "workspaces/examples/mc-01-capital-markets",
        "--as-of",
        "2026-12-20T10:00:00-05:00",
    )
    assert proc_eval.returncode == int(ExitCode.OK), proc_eval.stderr
    eval_payload = _assert_valid_envelope(proc_eval)
    data = eval_payload["data"]
    assert isinstance(data, dict)
    variants = {v["variant_id"]: v for v in data["variants"]}
    assert variants["A"]["is_non_ai_baseline"] is True
    assert variants["A"]["status"] == "admissible"
    assert variants["B"]["status"] == "admissible"


def test_sim1201_has_single_canonical_h01_and_duplicate_h01_triggers_warning(
    tmp_path: pathlib.Path,
) -> None:
    """SIM-12-01 has canonical handover/H01_handover.md only; duplicate in R1 triggers warning."""
    sim_root = REPO_ROOT / "workspaces/examples/sim-12-01-wealth"
    assert (sim_root / "handover/H01_handover.md").is_file()
    assert not (sim_root / "revisions/R1/H01_handover.md").exists()

    ws = tmp_path / "dup_h01_ws"
    shutil.copytree(sim_root, ws)
    shutil.copy2(ws / "handover/H01_handover.md", ws / "revisions/R1/H01_handover.md")
    proc = _run_cli(
        "handover",
        "--workspace",
        str(ws),
        "--profile",
        "profiles/examples/synthetic-manual/profile.yaml",
        "--verify",
    )
    payload = _assert_valid_envelope(proc)
    findings = payload["findings"]
    assert isinstance(findings, list)
    assert any(f["code"] == "DUPLICATE_H01_IN_REVISION" for f in findings)
