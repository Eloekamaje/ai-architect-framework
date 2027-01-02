"""CLI Contract v1.0 entrypoint for architect-kernel (ADR-007 · MVP-0B)."""

from __future__ import annotations

import argparse
import pathlib
import sys
from collections.abc import Sequence
from typing import NoReturn

from architect_kernel import CONTRACT_VERSION
from architect_kernel.cli_m1 import (
    run_assess_exposure,
    run_check_lesson,
    run_check_model,
    run_edd_grade,
)
from architect_kernel.contract import CliResponse, ExitCode, Finding
from architect_kernel.rules.access import check_access
from architect_kernel.rules.evaluator import evaluate_workspace
from architect_kernel.rules.neutrality import check_neutrality, prepare_blind_pack
from architect_kernel.workspace.handover import handle_handover
from architect_kernel.workspace.recovery import recover_workspace
from architect_kernel.workspace.revisions import propose_revision
from architect_kernel.workspace.validator import validate_workspace_full


class ContractArgumentError(Exception):
    """Raised when CLI invocation violates CLI Contract v1.0 syntax."""


class _ContractArgumentParser(argparse.ArgumentParser):
    """ArgumentParser that raises instead of calling sys.exit directly."""

    def error(self, message: str) -> NoReturn:
        raise ContractArgumentError(message)


def _build_parser() -> _ContractArgumentParser:
    parser = _ContractArgumentParser(
        prog="architect-kernel",
        description="Minimal deterministic local validation kernel (CLI Contract v1.0, ADR-007).",
    )
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="json",
        help="Output format on stdout (default: json).",
    )
    parser.add_argument(
        "--contract-version",
        default="1",
        help="Requested CLI Contract major version (supported: 1 or 1.0).",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_validate = sub.add_parser(
        "validate", help="Validate mandate workspace schemas, sealed SHA-256 chain and decisions."
    )
    p_validate.add_argument("--workspace", required=True, type=pathlib.Path)
    p_validate.add_argument("--profile", required=False, type=pathlib.Path)

    p_eval = sub.add_parser("evaluate", help="Deterministic G08 Decimal evaluation (AC13, MC-01).")
    p_eval.add_argument("--workspace", required=True, type=pathlib.Path)
    p_eval.add_argument("--revision", required=False, default=None)
    p_eval.add_argument("--as-of", required=False, default=None)

    p_access = sub.add_parser(
        "check-access", help="5D evidence access/expiry checks (AC03/AC04/AC08/AC20/AC17-core)."
    )
    p_access.add_argument("--workspace", required=True, type=pathlib.Path)
    p_access.add_argument("--profile", required=True, type=pathlib.Path)
    p_access.add_argument("--actor", required=True)
    p_access.add_argument("--usage", required=True)
    p_access.add_argument("--destination", required=True)
    p_access.add_argument("--as-of", required=True)

    p_blind = sub.add_parser(
        "prepare-blind-pack", help="Whitelist REX blind pack projection (AC05)."
    )
    p_blind.add_argument("--workspace", required=True, type=pathlib.Path)
    p_blind.add_argument("--output", required=True, type=pathlib.Path)

    p_neut = sub.add_parser("check-neutrality", help="REX neutrality verification (AC05).")
    p_neut.add_argument("--pack", required=True, type=pathlib.Path)

    p_prop = sub.add_parser(
        "propose-revision", help="Transactional HEAD.json publication (ADR-002 · TR26 · AC01)."
    )
    p_prop.add_argument("--workspace", required=True, type=pathlib.Path)
    p_prop.add_argument("--parent", required=True)
    p_prop.add_argument("--expected-state-version", required=True, type=int)
    p_prop.add_argument("--input", required=True, type=pathlib.Path)

    p_hand = sub.add_parser("handover", help="Formal H01 handover generate/verify (AC17-core).")
    p_hand.add_argument("--workspace", required=True, type=pathlib.Path)
    p_hand.add_argument("--profile", required=True, type=pathlib.Path)
    hand_mode = p_hand.add_mutually_exclusive_group()
    hand_mode.add_argument("--verify", action="store_true")
    hand_mode.add_argument("--generate", action="store_true")

    p_rec = sub.add_parser(
        "recover", help="Incomplete staging/crash inspection & quarantine (ADR-002)."
    )
    p_rec.add_argument("--workspace", required=True, type=pathlib.Path)
    rec_mode = p_rec.add_mutually_exclusive_group()
    rec_mode.add_argument("--inspect", action="store_true")
    rec_mode.add_argument("--quarantine", action="store_true")

    p_model = sub.add_parser(
        "check-model", help="Versioned model lifecycle & manual fallback check (I06 / AC06)."
    )
    p_model.add_argument("--events", required=True, type=pathlib.Path)
    p_model.add_argument("--as-of", required=True)
    p_model.add_argument("--no-manual-fallback", action="store_true")

    p_lesson = sub.add_parser(
        "check-lesson", help="Lesson sharing withdrawal & dependent re-exam check (I12 / AC12)."
    )
    p_lesson.add_argument("--registry", required=True, type=pathlib.Path)
    p_lesson.add_argument("--lesson-id", required=True)
    p_lesson.add_argument("--target", required=True)
    p_lesson.add_argument("--as-of", required=True)
    p_lesson.add_argument("--presented-visa", required=False, default=None)

    p_exp = sub.add_parser(
        "assess-exposure", help="Late exposure & PB-11/L25/L26 containment check (AC22)."
    )
    p_exp.add_argument("--incident", required=True, type=pathlib.Path)
    p_exp.add_argument("--l26-act", required=False, default=None)

    p_edd = sub.add_parser(
        "edd-grade", help="Deterministic EDD code graders & pass@k / pass^k (M1-03)."
    )
    p_edd.add_argument("--scenarios", required=True, type=pathlib.Path)
    p_edd.add_argument("--trials", required=True, type=pathlib.Path)
    p_edd.add_argument("--k", required=False, type=int, default=3)

    return parser


def execute(argv: Sequence[str]) -> tuple[CliResponse, str, str]:
    """Execute CLI Contract v1.0 and return (response, fmt, stderr_msg)."""
    parser = _build_parser()
    fmt = "json"
    for idx, tok in enumerate(argv):
        if tok == "--format" and idx + 1 < len(argv) and argv[idx + 1] in ("json", "text"):
            fmt = argv[idx + 1]
        elif tok.startswith("--format="):
            candidate = tok.split("=", 1)[1]
            if candidate in ("json", "text"):
                fmt = candidate

    try:
        ns = parser.parse_args(list(argv))
    except ContractArgumentError as exc:
        resp = CliResponse(
            command="cli",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="CLI_USAGE_ERROR",
                    severity="blocking",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref="argv",
                    message=str(exc),
                )
            ],
        )
        return resp, fmt, f"CLI usage error: {exc}"

    fmt = str(ns.format)
    req_ver = str(ns.contract_version)
    if req_ver not in ("1", CONTRACT_VERSION):
        msg = (
            f"Unsupported --contract-version '{req_ver}' "
            f"(supported: '1' or '{CONTRACT_VERSION}')."
        )
        resp = CliResponse(
            command=str(ns.command),
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={"requested_contract_version": req_ver, "supported": ["1", CONTRACT_VERSION]},
            findings=[
                Finding(
                    code="UNSUPPORTED_CONTRACT_VERSION",
                    severity="blocking",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref="--contract-version",
                    message=msg,
                )
            ],
        )
        return resp, fmt, msg

    cmd = str(ns.command)
    if cmd == "validate":
        resp = validate_workspace_full(ns.workspace, profile_path=ns.profile)
    elif cmd == "evaluate":
        resp = evaluate_workspace(ns.workspace, revision=ns.revision, as_of=ns.as_of)
    elif cmd == "check-access":
        resp = check_access(
            ns.workspace,
            ns.profile,
            actor=str(ns.actor),
            usage=str(ns.usage),
            destination=str(ns.destination),
            as_of=str(ns.as_of),
        )
    elif cmd == "prepare-blind-pack":
        resp = prepare_blind_pack(ns.workspace, ns.output)
    elif cmd == "check-neutrality":
        resp = check_neutrality(ns.pack)
    elif cmd == "propose-revision":
        resp = propose_revision(
            ns.workspace,
            parent=str(ns.parent),
            expected_state_version=int(ns.expected_state_version),
            input_dir=ns.input,
        )
    elif cmd == "handover":
        resp = handle_handover(ns.workspace, ns.profile, generate=bool(ns.generate))
    elif cmd == "recover":
        resp = recover_workspace(ns.workspace, quarantine=bool(ns.quarantine))
    elif cmd == "check-model":
        resp = run_check_model(
            ns.events,
            as_of=str(ns.as_of),
            manual_non_ai_route_available=not bool(ns.no_manual_fallback),
        )
    elif cmd == "check-lesson":
        resp = run_check_lesson(
            ns.registry,
            lesson_id=str(ns.lesson_id),
            target_population=str(ns.target),
            as_of=str(ns.as_of),
            presented_visa_ref=ns.presented_visa,
        )
    elif cmd == "assess-exposure":
        resp = run_assess_exposure(ns.incident, l26_resume_act_ref=ns.l26_act)
    elif cmd == "edd-grade":
        resp = run_edd_grade(ns.scenarios, ns.trials, k=int(ns.k))
    else:  # pragma: no cover - unreachable due to argparse required subparsers
        resp = CliResponse(
            command="cli",
            exit_code=ExitCode.USAGE_OR_SCHEMA_ERROR,
            data={},
            findings=[
                Finding(
                    code="UNKNOWN_COMMAND",
                    severity="blocking",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref=cmd,
                    message=f"Unknown command: {cmd}",
                )
            ],
        )

    stderr_msg = (
        f"{cmd} completed with exit_code={int(resp.exit_code)} "
        f"({len(resp.findings)} finding(s))"
    )
    return resp, fmt, stderr_msg


def main(argv: Sequence[str] | None = None) -> int:
    """Process entrypoint for `architect-kernel`."""
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        response, fmt, stderr_msg = execute(args)
    except Exception as exc:  # pragma: no cover - defensive contract fallback
        response = CliResponse(
            command="cli",
            exit_code=ExitCode.INTERNAL_ERROR,
            data={},
            findings=[
                Finding(
                    code="INTERNAL_UNHANDLED_ERROR",
                    severity="fatal",
                    contract_ref="ADR-007/CLI-v1.0",
                    artifact_ref="architect-kernel",
                    message=str(exc) or exc.__class__.__name__,
                )
            ],
        )
        fmt = "json"
        stderr_msg = f"Internal kernel error: {exc}"

    if fmt == "json":
        sys.stdout.write(response.render_json() + "\n")
    else:
        sys.stdout.write(response.render_text() + "\n")
    if stderr_msg:
        sys.stderr.write(stderr_msg + "\n")
    return int(response.exit_code)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
