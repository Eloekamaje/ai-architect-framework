"""Acceptance tests for AC13, E07, E08 & MC-01 (B2-01 Decimal evaluator)."""

from __future__ import annotations

import json
import pathlib
import shutil
import subprocess
import sys
from decimal import Decimal
from typing import Any

from architect_kernel.contract import ExitCode
from architect_kernel.rules.evaluator import compute_mc01_delta_pp, evaluate_workspace

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    exe = pathlib.Path(sys.executable).parent / "architect-kernel"
    cmd = [str(exe), *args] if exe.is_file() else [sys.executable, "-m", "architect_kernel", *args]
    return subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, check=False)


def test_ac13_nominal_sim1201_reproduces_exact_decimal_metrics() -> None:
    proc = _run_cli(
        "--format",
        "json",
        "evaluate",
        "--workspace",
        "workspaces/examples/sim-12-01-wealth",
    )
    assert proc.returncode == int(ExitCode.OK), proc.stderr
    payload = json.loads(proc.stdout)
    variants: dict[str, dict[str, Any]] = {
        v["variant_id"]: v for v in payload["data"]["variants"]
    }

    assert variants["A"]["is_non_ai_baseline"] is True
    assert variants["A"]["standard_rate_pct"] == "95.00"
    assert variants["A"]["exception_rate_pct"] == "60.00"
    assert variants["A"]["total_rate_pct"] == "89.17"
    assert variants["A"]["status"] == "below_exception_threshold"

    assert variants["B"]["standard_rate_pct"] == "95.50"
    assert variants["B"]["exception_rate_pct"] == "90.00"
    assert variants["B"]["total_rate_pct"] == "94.58"
    assert variants["B"]["net_successes_vs_baseline"] == 13
    assert variants["B"]["marginal_cost_vs_baseline"] == "160.00"
    assert variants["B"]["cost_per_net_success"] == "12.31"
    assert variants["B"]["status"] == "admissible"

    assert variants["C"]["critical_errors_count"] == 1
    assert variants["C"]["status"] == "eliminated_non_compensable"


def test_ac13_reclassify_ex17_failed_drops_b_to_87_50_pct_and_13_33_cad_blocking(
    tmp_path: pathlib.Path,
) -> None:
    ws = tmp_path / "sim1201"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth", ws)
    g08 = ws / "revisions/R1/G08_comparison.csv"
    text = g08.read_text(encoding="utf-8")
    # Reclassify EX-17 from passed to failed: B goes from 36/40 to 35/40
    updated = text.replace(
        "SIM-12-01,B,P02 P03 P09,200,191,40,36,0,1360",
        "SIM-12-01,B,P02 P03 P09,200,191,40,35,0,1360",
    )
    assert updated != text
    g08.write_text(updated, encoding="utf-8")

    resp = evaluate_workspace(ws)
    assert resp.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    variants = {v["variant_id"]: v for v in resp.data["variants"]}
    assert variants["B"]["exception_rate_pct"] == "87.50"
    assert variants["B"]["total_rate_pct"] == "94.17"
    assert variants["B"]["net_successes_vs_baseline"] == 12
    assert variants["B"]["cost_per_net_success"] == "13.33"
    assert variants["B"]["status"] == "below_exception_threshold"
    assert resp.data["any_admissible_variant"] is False


def test_e08_zero_denominator_and_missing_non_ai_baseline_block(tmp_path: pathlib.Path) -> None:
    ws = tmp_path / "zero_denom"
    shutil.copytree(REPO_ROOT / "workspaces/examples/sim-12-01-wealth", ws)
    g08 = ws / "revisions/R1/G08_comparison.csv"
    g08.write_text(
        "campaign_id,variant_id,architecture_options_ref,standard_cases_total,"
        "standard_cases_passed,exception_cases_total,exception_cases_passed,"
        "critical_errors_count,total_cost_amount,currency,measurement_date,"
        "evidence_ref,evidence_availability,non_ai_baseline_flag\n"
        "C0,A,P02,0,0,0,0,0,100,CAD,2026-12-20,EV-1,present,true\n",
        encoding="utf-8",
    )
    resp = evaluate_workspace(ws)
    assert resp.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "ZERO_DENOMINATOR" for f in resp.findings)

    # Missing non-AI baseline must also block
    g08.write_text(
        "campaign_id,variant_id,architecture_options_ref,standard_cases_total,"
        "standard_cases_passed,exception_cases_total,exception_cases_passed,"
        "critical_errors_count,total_cost_amount,currency,measurement_date,"
        "evidence_ref,evidence_availability,non_ai_baseline_flag\n"
        "C0,B,P12,100,98,40,38,0,1000,CAD,2026-12-20,EV-2,present,false\n",
        encoding="utf-8",
    )
    resp2 = evaluate_workspace(ws)
    assert resp2.exit_code == ExitCode.POLICY_OR_INVARIANT_BLOCKED
    assert any(f.code == "NON_AI_BASELINE_MISSING" for f in resp2.findings)


def test_mc01_percentage_point_variation_exact_decimal() -> None:
    assert compute_mc01_delta_pp(Decimal("2.00"), Decimal("-1.00")) == Decimal("-3.00")
