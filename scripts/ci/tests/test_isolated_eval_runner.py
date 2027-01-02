#!/usr/bin/env python3
"""Real-shell regression tests for evals/human-protocols/run-isolated-frame-mandate-eval.sh (REV-R12.1).

All tests execute the single testable shell runner directly against temporary
synthetic repositories and a fake `claude` executable — never invoking a real
model and never mutating the real repository.
"""

from __future__ import annotations

import csv
import os
import pathlib
import re
import shutil
import stat
import subprocess
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
RUNNER_SCRIPT = REPO_ROOT / "evals/human-protocols/run-isolated-frame-mandate-eval.sh"
SHARED_RUNNER_SCRIPT = REPO_ROOT / "evals/human-protocols/run-isolated-skill-eval.sh"
MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def _parse_kv_stdout(stdout: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for line in stdout.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            parsed[k.strip()] = v.strip()
    return parsed


def _make_fake_claude(bin_dir: pathlib.Path, launch_log: pathlib.Path) -> pathlib.Path:
    fake = bin_dir / "fake-claude"
    fake.write_text(
        "#!/usr/bin/env bash\n"
        "set -euo pipefail\n"
        f"printf 'PWD=%s\\nARGS=%s\\n' \"$(pwd -P)\" \"$*\" > \"{launch_log}\"\n"
        "exit 0\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)
    return fake


def _create_synthetic_repo(root: pathlib.Path) -> None:
    """Create a minimal self-contained synthetic repository mirroring MVP-0A layout."""
    files = {
        "framework/skills/frame-mandate/SKILL.md": "---\nname: frame-mandate\ndescription: synthetic\n---\n",
        "framework/skills/frame-mandate/references/discovery-questioning-guide.md": "# guide\n",
        "framework/skills/frame-mandate/references/expert-prioritization-and-option-generation.md": "# expert prioritization\n",
        "framework/skills/frame-mandate/references/context-loading-and-catalog-routing.md": "# routing\n",
        "framework/skills/frame-mandate/references/evidence-and-framing-checklist.md": "# checklist\n",
        "framework/skills/frame-mandate/assets/discovery-output-skeleton.md": "# skeleton\n",
        "framework/skills/compare-options/SKILL.md": "---\nname: compare-options\ndescription: synthetic\n---\n",
        "framework/skills/compare-options/references/catalog-routing-and-aws-governance.md": "# routing\n",
        "framework/skills/compare-options/references/option-design-and-comparison-guide.md": "# comparison\n",
        "framework/skills/compare-options/references/g08-neutrality-and-evidence-checklist.md": "# checklist\n",
        "framework/skills/compare-options/assets/comparison-dossier-skeleton.md": "# dossier\n",
        "framework/policies/README.md": "# policies\n",
        "framework/policies/adaptive-interaction-policy.md": "# adaptive interaction policy\n",
        "framework/policies/expert-discovery-policy.md": "# expert discovery policy\n",
        "framework/catalogs/enterprise-principles.yaml": "catalog_id: synthetic\n",
        "framework/catalogs/architecture-patterns/index.yaml": "catalog_id: synthetic\n",
        "framework/catalogs/risks-and-mitigations/index.yaml": "catalog_id: synthetic\n",
        "framework/catalogs/authorities/decision-rights.yaml": "catalog_id: synthetic\n",
        "framework/catalogs/evaluation-criteria/criteria.yaml": "catalog_id: synthetic\n",
        "framework/templates/G01_framing.md": "# G01 synthetic\n",
        "framework/templates/G08_comparison.csv": "campaign_id,variant_id\n",
        "framework/templates/G09_committee_note.md": "# G09 synthetic\n",
        "framework/templates/H01_handover.md": "# H01 synthetic\n",
        "profiles/examples/synthetic-agentic/profile.yaml": "profile_id: synthetic-agentic\n",
        "profiles/examples/synthetic-agentic/authorities.csv": "act_id,role\nL01,Sponsor\n",
        "profiles/examples/synthetic-manual/profile.yaml": "profile_id: synthetic-manual\n",
        "profiles/examples/synthetic-manual/authorities.csv": "act_id,role\nL01,Sponsor\n",
        "providers/aws/manifest.json": '{"provider_id": "aws"}\n',
        # Forbidden evaluation/docs/git trees that must NEVER leak into EVAL_DIR
        "evals/behavioral/frame-mandate/scenarios.md": "SECRET EXPECTED ANSWERS\n",
        "evals/human-protocols/frame-mandate-evaluation-rubric.md": "RUBRIC\n",
        "docs/architecture/review-resolution-matrix.md": "HISTORY\n",
        ".git/HEAD": "ref: refs/heads/synthetic\n",
    }
    for rel, content in files.items():
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


class TestIsolatedEvalRunnerR12_1(unittest.TestCase):
    """Real-shell behavioral regression tests for REV-R12.1 fail-closed isolation."""

    def setUp(self) -> None:
        self._base = tempfile.TemporaryDirectory(prefix="rev-r12-1-test-")
        self.base_path = pathlib.Path(self._base.name).resolve()
        self.synthetic_repo = self.base_path / "synthetic-repo"
        self.tmp_base = self.base_path / "tmp-evals"
        self.bin_dir = self.base_path / "bin"
        self.launch_log = self.base_path / "fake-claude-launched.log"

        self.synthetic_repo.mkdir()
        self.tmp_base.mkdir()
        self.bin_dir.mkdir()

        _create_synthetic_repo(self.synthetic_repo)
        self.fake_claude = _make_fake_claude(self.bin_dir, self.launch_log)

    def tearDown(self) -> None:
        # Restore permissions inside base_path so TemporaryDirectory cleanup never fails.
        for root, dirs, files in os.walk(self.base_path, topdown=True):
            p_root = pathlib.Path(root)
            try:
                p_root.chmod(0o700)
            except OSError:
                pass
            for name in dirs:
                dp = p_root / name
                if not dp.is_symlink():
                    try:
                        dp.chmod(0o700)
                    except OSError:
                        pass
            for name in files:
                fp = p_root / name
                if not fp.is_symlink():
                    try:
                        fp.chmod(0o600)
                    except OSError:
                        pass
        self._base.cleanup()

    def _run_runner(
        self,
        args: list[str],
        cwd: pathlib.Path | None = None,
        env_overrides: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        if env_overrides:
            env.update(env_overrides)
        return subprocess.run(
            [str(RUNNER_SCRIPT), *args],
            cwd=str(cwd or self.synthetic_repo),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def _prepare_agentic(self, extra_args: list[str] | None = None) -> tuple[pathlib.Path, str]:
        args = [
            "prepare",
            "--mode",
            "agentic",
            "--repo-root",
            str(self.synthetic_repo),
            "--tmp-base",
            str(self.tmp_base),
        ]
        if extra_args:
            args.extend(extra_args)
        proc = self._run_runner(args)
        self.assertEqual(proc.returncode, 0, msg=f"stderr={proc.stderr}\nstdout={proc.stdout}")
        kv = _parse_kv_stdout(proc.stdout)
        eval_dir = pathlib.Path(kv["EVAL_DIR"])
        session = kv["EVAL_SESSION"]
        return eval_dir, session

    def test_nominal_agentic_prepare_launch_and_safe_cleanup(self) -> None:
        eval_dir, session = self._prepare_agentic()

        # Mandatory whitelisted resources exist at canonical root paths; forbidden paths and optional AWS pack absent.
        self.assertTrue((eval_dir / ".claude/skills/frame-mandate/SKILL.md").is_file())
        self.assertTrue((eval_dir / "framework/policies/adaptive-interaction-policy.md").is_file())
        self.assertTrue((eval_dir / "framework/policies/expert-discovery-policy.md").is_file())
        self.assertTrue((eval_dir / "framework/templates/G01_framing.md").is_file())
        self.assertTrue((eval_dir / "profiles/examples/synthetic-agentic/profile.yaml").is_file())
        self.assertFalse((eval_dir / ".claude/policies").exists())
        self.assertFalse((eval_dir / "evals").exists())
        self.assertFalse((eval_dir / "docs").exists())
        self.assertFalse((eval_dir / ".git").exists())
        self.assertFalse((eval_dir / "providers/aws").exists())

        # Read-only permissions applied to copied framework, profiles, and skills.
        for ro_file in (
            eval_dir / "framework/policies/adaptive-interaction-policy.md",
            eval_dir / "framework/policies/expert-discovery-policy.md",
            eval_dir / "framework/templates/G01_framing.md",
            eval_dir / "profiles/examples/synthetic-agentic/profile.yaml",
            eval_dir / ".claude/skills/frame-mandate/SKILL.md",
        ):
            self.assertEqual(ro_file.stat().st_mode & 0o222, 0)

        # Launch fake Claude inside verified isolated directory.
        launch = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertEqual(launch.returncode, 0, msg=launch.stderr)
        self.assertTrue(self.launch_log.is_file())
        log_kv = _parse_kv_stdout(self.launch_log.read_text(encoding="utf-8"))
        self.assertEqual(log_kv["PWD"], str(eval_dir.resolve()))
        self.assertNotIn("--add-dir", log_kv.get("ARGS", ""))

        # Safe cleanup removes ONLY eval_dir.
        cleanup = self._run_runner(
            [
                "cleanup",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)
        self.assertFalse(eval_dir.exists())

    def test_nominal_run_launches_in_isolated_dir_and_auto_cleans_up(self) -> None:
        proc = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        self.assertTrue(self.launch_log.is_file())
        log_kv = _parse_kv_stdout(self.launch_log.read_text(encoding="utf-8"))
        launched_dir = pathlib.Path(log_kv["PWD"])
        self.assertEqual(launched_dir.parent, self.tmp_base)
        self.assertTrue(launched_dir.name.startswith("eval-frame-mandate-agentic-"))
        self.assertFalse(launched_dir.exists(), "Workspace should be auto-cleaned after run")

    def test_nominal_manual_mode_and_optional_aws_pack(self) -> None:
        manual = self._run_runner(
            [
                "prepare",
                "--mode",
                "manual",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(manual.returncode, 0, msg=manual.stderr)
        manual_dir = pathlib.Path(_parse_kv_stdout(manual.stdout)["EVAL_DIR"])
        self.assertTrue((manual_dir / "mandate/revisions/R1/G01_framing.md").is_file())
        self.assertTrue((manual_dir / "profiles/examples/synthetic-manual/profile.yaml").is_file())
        self.assertTrue((manual_dir / "framework/skills/frame-mandate/SKILL.md").is_file())
        self.assertTrue((manual_dir / "framework/policies/adaptive-interaction-policy.md").is_file())

        aws_dir, _ = self._prepare_agentic(extra_args=["--include-aws"])
        self.assertTrue((aws_dir / "providers/aws/manifest.json").is_file())
        self.assertEqual((aws_dir / "providers/aws/manifest.json").stat().st_mode & 0o222, 0)

    def test_fails_closed_on_missing_mandatory_template_and_copy_failure(self) -> None:
        # Case 1: Missing mandatory template G01_framing.md
        (self.synthetic_repo / "framework/templates/G01_framing.md").unlink()
        proc = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(self.launch_log.exists(), "Claude must NOT launch when G01 template is missing")
        self.assertEqual(list(self.tmp_base.iterdir()), [], "Partial workspace must be cleaned up on failure")

        # Case 2: Unreadable framework/templates/ directory causing cp failure (reproduced defect #2)
        (self.synthetic_repo / "framework/templates/G01_framing.md").write_text("# G01\n", encoding="utf-8")
        templates_dir = self.synthetic_repo / "framework/templates"
        templates_dir.chmod(0o000)
        try:
            proc2 = self._run_runner(
                [
                    "run",
                    "--mode",
                    "agentic",
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(self.fake_claude),
                ]
            )
            self.assertNotEqual(proc2.returncode, 0)
            self.assertFalse(self.launch_log.exists(), "Claude must NOT launch after failed template copy")
        finally:
            templates_dir.chmod(0o700)

    def test_fails_closed_on_missing_mandatory_profile(self) -> None:
        (self.synthetic_repo / "profiles/examples/synthetic-agentic/profile.yaml").unlink()
        proc = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(self.launch_log.exists(), "Claude must NOT launch when mandatory profile is missing")
        self.assertEqual(list(self.tmp_base.iterdir()), [])

    def test_fails_closed_on_missing_mandatory_shared_interaction_policy(self) -> None:
        # Case 1: Missing from source repo prevents prepare & launch in `run`
        (self.synthetic_repo / "framework/policies/adaptive-interaction-policy.md").unlink()
        proc = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("adaptive-interaction-policy.md", proc.stderr)
        self.assertFalse(
            self.launch_log.exists(),
            "Claude must NOT launch when mandatory shared interaction policy is missing in source",
        )
        self.assertEqual(list(self.tmp_base.iterdir()), [])

        # Case 2: Removed from prepared isolated workspace prevents `launch`
        (self.synthetic_repo / "framework/policies/adaptive-interaction-policy.md").write_text(
            "# policy\n", encoding="utf-8"
        )
        eval_dir, session = self._prepare_agentic()
        policies_dir = eval_dir / "framework/policies"
        policies_dir.chmod(0o700)
        (policies_dir / "adaptive-interaction-policy.md").unlink()
        policies_dir.chmod(0o500)
        launch = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch.returncode, 0)
        self.assertIn("adaptive-interaction-policy.md", launch.stderr)
        self.assertFalse(
            self.launch_log.exists(),
            "Claude must NOT launch when shared interaction policy disappears from workspace",
        )

    def test_fails_closed_on_missing_expert_discovery_policy_r15(self) -> None:
        (self.synthetic_repo / "framework/policies/expert-discovery-policy.md").unlink()
        proc = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("expert-discovery-policy.md", proc.stderr)
        self.assertFalse(
            self.launch_log.exists(),
            "Claude must NOT launch when mandatory expert discovery policy is missing",
        )
        self.assertEqual(list(self.tmp_base.iterdir()), [])

    def test_rejects_forbidden_evals_directory_and_blocks_launch(self) -> None:
        # Reproduced defect #1: forbidden evals/ directory injected into workspace before launch
        eval_dir, session = self._prepare_agentic()
        (eval_dir / "evals").mkdir()
        (eval_dir / "evals/leak.md").write_text("leaked rubric\n", encoding="utf-8")

        launch = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch.returncode, 0)
        self.assertIn("evals", launch.stderr)
        self.assertFalse(self.launch_log.exists(), "Claude must NOT launch when forbidden evals/ exists")

        # Also rejected during prepare when nested in --mandate-input
        bad_input = self.base_path / "bad-input-evals"
        (bad_input / "evals").mkdir(parents=True)
        prep = self._run_runner(
            [
                "prepare",
                "--mode",
                "agentic",
                "--mandate-input",
                str(bad_input),
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(prep.returncode, 0)
        self.assertNotIn("EVAL_DIR=", prep.stdout)

    def test_rejects_forbidden_docs_directory_and_blocks_launch(self) -> None:
        eval_dir, session = self._prepare_agentic()
        (eval_dir / "docs").mkdir()
        launch = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch.returncode, 0)
        self.assertIn("docs", launch.stderr)
        self.assertFalse(self.launch_log.exists(), "Claude must NOT launch when forbidden docs/ exists")

    def test_rejects_forbidden_git_directory_and_blocks_launch(self) -> None:
        eval_dir, session = self._prepare_agentic()
        (eval_dir / ".git").mkdir()
        launch = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch.returncode, 0)
        self.assertIn(".git", launch.stderr)
        self.assertFalse(self.launch_log.exists(), "Claude must NOT launch when forbidden .git/ exists")

    def test_fails_closed_on_failed_cd_and_prevents_launch_in_original_dir(self) -> None:
        # Reproduced defect #3: failed cd into EVAL_DIR must NOT launch Claude in REPO_ROOT.
        eval_dir, session = self._prepare_agentic()
        eval_dir.chmod(0o400)  # remove execute bit so `cd "$eval_dir"` fails
        try:
            launch = self._run_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    session,
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(self.fake_claude),
                ],
                cwd=self.synthetic_repo,
            )
            self.assertNotEqual(launch.returncode, 0)
            self.assertIn("cd", launch.stderr.lower())
            self.assertFalse(
                self.launch_log.exists(),
                "Claude must NEVER execute in the original directory after failed cd",
            )
        finally:
            eval_dir.chmod(0o700)

    def test_rejects_unexpected_symbolic_link_in_source_and_workspace(self) -> None:
        # Subtest 1: Symlink planted inside source template tree before prepare/run
        evil_src_link = self.synthetic_repo / "framework/templates/leak-link"
        evil_src_link.symlink_to(self.synthetic_repo / "evals")
        try:
            proc = self._run_runner(
                [
                    "run",
                    "--mode",
                    "agentic",
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(self.fake_claude),
                ]
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("symbolique", proc.stderr.lower())
            self.assertFalse(self.launch_log.exists())
        finally:
            evil_src_link.unlink()

        # Subtest 2: Symlink planted inside prepared workspace before launch
        eval_dir, session = self._prepare_agentic()
        (eval_dir / "mandate/leak").symlink_to(self.synthetic_repo / "evals")
        launch = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch.returncode, 0)
        self.assertIn("symbolique", launch.stderr.lower())
        self.assertFalse(self.launch_log.exists())

    def test_prevents_launch_on_mktemp_mkdir_chmod_and_add_dir_failures(self) -> None:
        # 1. mktemp failure (unwritable tmp-base)
        ro_tmp = self.base_path / "ro-tmp"
        ro_tmp.mkdir()
        ro_tmp.chmod(0o500)
        try:
            proc_mktemp = self._run_runner(
                [
                    "run",
                    "--mode",
                    "agentic",
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(ro_tmp),
                    "--claude-cmd",
                    str(self.fake_claude),
                ]
            )
            self.assertNotEqual(proc_mktemp.returncode, 0)
            self.assertFalse(self.launch_log.exists())
        finally:
            ro_tmp.chmod(0o700)

        # 2. tmp-base inside repo root rejected
        inside_tmp = self.synthetic_repo / "nested-tmp"
        inside_tmp.mkdir()
        proc_inside = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(inside_tmp),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(proc_inside.returncode, 0)
        self.assertFalse(self.launch_log.exists())

        # 3. mkdir failure via failing shim on PATH
        fail_mkdir_bin = self.base_path / "fail-mkdir-bin"
        fail_mkdir_bin.mkdir()
        fake_mkdir = fail_mkdir_bin / "mkdir"
        fake_mkdir.write_text("#!/usr/bin/env bash\nexit 1\n", encoding="utf-8")
        fake_mkdir.chmod(0o755)
        proc_mkdir = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ],
            env_overrides={"PATH": f"{fail_mkdir_bin}:{os.environ['PATH']}"},
        )
        self.assertNotEqual(proc_mkdir.returncode, 0)
        self.assertFalse(self.launch_log.exists())
        self.assertEqual(list(self.tmp_base.iterdir()), [])

        # 4. chmod failure via failing shim on PATH
        fail_bin = self.base_path / "fail-chmod-bin"
        fail_bin.mkdir()
        fake_chmod = fail_bin / "chmod"
        fake_chmod.write_text("#!/usr/bin/env bash\nexit 1\n", encoding="utf-8")
        fake_chmod.chmod(0o755)
        proc_chmod = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ],
            env_overrides={"PATH": f"{fail_bin}:{os.environ['PATH']}"},
        )
        self.assertNotEqual(proc_chmod.returncode, 0)
        self.assertIn("chmod", proc_chmod.stderr.lower())
        self.assertFalse(self.launch_log.exists())

        # 5. --add-dir passed to launch rejected
        eval_dir, session = self._prepare_agentic()
        proc_add_dir = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
                "--",
                "--add-dir",
                str(self.synthetic_repo),
            ]
        )
        self.assertNotEqual(proc_add_dir.returncode, 0)
        self.assertIn("--add-dir", proc_add_dir.stderr)
        self.assertFalse(self.launch_log.exists())

    def test_safe_cleanup_refuses_wrong_session_unrelated_dirs_and_symlinks(self) -> None:
        eval_dir, session = self._prepare_agentic()

        # 1. Wrong session token -> refuses and preserves workspace
        wrong_sess = self._run_runner(
            [
                "cleanup",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                "wrong-session-token",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(wrong_sess.returncode, 0)
        self.assertTrue(eval_dir.exists())

        # 2. Unrelated directory under tmp_base without sandbox marker -> refuses
        unrelated = self.tmp_base / "eval-frame-mandate-agentic-unrelated"
        unrelated.mkdir()
        sentinel = unrelated / "keep.txt"
        sentinel.write_text("do not delete\n", encoding="utf-8")
        bad_cleanup = self._run_runner(
            [
                "cleanup",
                "--eval-dir",
                str(unrelated),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(bad_cleanup.returncode, 0)
        self.assertTrue(sentinel.is_file())

        # 3. Symlink targeting a valid directory -> refuses and preserves target
        link_path = self.tmp_base / "eval-frame-mandate-agentic-symlink"
        link_path.symlink_to(eval_dir)
        sym_cleanup = self._run_runner(
            [
                "cleanup",
                "--eval-dir",
                str(link_path),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(sym_cleanup.returncode, 0)
        self.assertTrue(eval_dir.exists())
        link_path.unlink()

        # 4. Repo root target -> refuses and preserves repo
        repo_cleanup = self._run_runner(
            [
                "cleanup",
                "--eval-dir",
                str(self.synthetic_repo),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(repo_cleanup.returncode, 0)
        self.assertTrue(self.synthetic_repo.is_dir())

        # 5. Matching session token -> succeeds cleanly
        ok_cleanup = self._run_runner(
            [
                "cleanup",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(ok_cleanup.returncode, 0, msg=ok_cleanup.stderr)
        self.assertFalse(eval_dir.exists())

    def test_rejects_agentic_mode_with_synthetic_manual_profile(self) -> None:
        prep = self._run_runner(
            [
                "prepare",
                "--mode",
                "agentic",
                "--profile",
                "synthetic-manual",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(prep.returncode, 0)
        self.assertIn("synthetic-agentic", prep.stderr)
        self.assertEqual(list(self.tmp_base.iterdir()), [])

        run_proc = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--profile",
                "synthetic-manual",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(run_proc.returncode, 0)
        self.assertFalse(self.launch_log.exists())

    def test_rejects_manual_mode_with_synthetic_agentic_profile(self) -> None:
        prep = self._run_runner(
            [
                "prepare",
                "--mode",
                "manual",
                "--profile",
                "synthetic-agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(prep.returncode, 0)
        self.assertIn("synthetic-manual", prep.stderr)
        self.assertEqual(list(self.tmp_base.iterdir()), [])

        run_proc = self._run_runner(
            [
                "run",
                "--mode",
                "manual",
                "--profile",
                "synthetic-agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(run_proc.returncode, 0)
        self.assertFalse(self.launch_log.exists())

    def test_rejects_inconsistent_workspace_marker_before_launch(self) -> None:
        eval_dir, session = self._prepare_agentic()
        marker = eval_dir / ".eval-sandbox-marker"
        original_marker = marker.read_text(encoding="utf-8")

        # 1. Tamper marker to inconsistent mode/profile pair (agentic + synthetic-manual)
        marker.write_text(
            original_marker.replace("PROFILE=synthetic-agentic", "PROFILE=synthetic-manual"),
            encoding="utf-8",
        )
        launch1 = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch1.returncode, 0)
        self.assertIn("mode/profil", launch1.stderr.lower())
        self.assertFalse(self.launch_log.exists())

        # 2. Tamper marker to duplicate EVAL_SANDBOX_SESSION field
        marker.write_text(
            original_marker + f"EVAL_SANDBOX_SESSION={session}\n",
            encoding="utf-8",
        )
        launch2 = self._run_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch2.returncode, 0)
        self.assertFalse(self.launch_log.exists())

    def test_failed_preparation_does_not_reuse_preexisting_session_variables(self) -> None:
        # Remove mandatory template so prepare fails, while caller already has stale variables set.
        (self.synthetic_repo / "framework/templates/G01_framing.md").unlink()
        shell_snippet = (
            'export EVAL_DIR="/tmp/stale-previous-eval-dir"\n'
            'export EVAL_SESSION="stale-previous-session-token"\n'
            "unset EVAL_DIR EVAL_SESSION PREP_OUT\n"
            f'if PREP_OUT="$("{RUNNER_SCRIPT}" prepare --mode manual '
            f'--repo-root "{self.synthetic_repo}" --tmp-base "{self.tmp_base}")"; then\n'
            '  EVAL_DIR="$(printf "%s\\n" "$PREP_OUT" | sed -n "s/^EVAL_DIR=//p")"\n'
            '  EVAL_SESSION="$(printf "%s\\n" "$PREP_OUT" | sed -n "s/^EVAL_SESSION=//p")"\n'
            '  if [ -n "$EVAL_DIR" ] && [ -n "$EVAL_SESSION" ]; then\n'
            '    echo "Répertoire manuel isolé et vérifié : $EVAL_DIR"\n'
            "  else\n"
            "    unset EVAL_DIR EVAL_SESSION\n"
            "    false\n"
            "  fi\n"
            "else\n"
            '  printf "STATE_AFTER_FAILURE:DIR=%s:SESSION=%s\\n" "${EVAL_DIR:-}" "${EVAL_SESSION:-}"\n'
            "  false\n"
            "fi\n"
        )
        proc = subprocess.run(
            ["bash", "-c", shell_snippet],
            cwd=str(self.synthetic_repo),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(proc.returncode, 0, "Preparation failure must propagate to caller")
        self.assertNotIn("Répertoire manuel isolé et vérifié", proc.stdout)
        self.assertNotIn("stale-previous-eval-dir", proc.stdout)
        self.assertNotIn("stale-previous-session-token", proc.stdout)
        self.assertIn("STATE_AFTER_FAILURE:DIR=:SESSION=", proc.stdout)

    def test_rejects_missing_session_identifier_for_launch_and_cleanup(self) -> None:
        eval_dir, _ = self._prepare_agentic()

        for extra in ([], ["--expected-session", ""]):
            launch = self._run_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(eval_dir),
                    *extra,
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(self.fake_claude),
                ]
            )
            self.assertNotEqual(launch.returncode, 0)
            self.assertIn("expected-session", launch.stderr)
            self.assertFalse(self.launch_log.exists())

            cleanup = self._run_runner(
                [
                    "cleanup",
                    "--eval-dir",
                    str(eval_dir),
                    *extra,
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertNotEqual(cleanup.returncode, 0)
            self.assertIn("expected-session", cleanup.stderr)
            self.assertTrue(eval_dir.exists())

    def test_rejects_incorrect_and_regex_session_identifier_for_launch_and_cleanup(self) -> None:
        eval_dir, session = self._prepare_agentic()

        # Verify both ordinary wrong tokens and regex metacharacters (exact literal equality required)
        for bad_session in ("wrong-session-token", ".*", "[a-f0-9]+", f"{session}.*"):
            launch = self._run_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    bad_session,
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(self.fake_claude),
                ]
            )
            self.assertNotEqual(launch.returncode, 0, msg=f"bad_session={bad_session!r}")
            self.assertFalse(self.launch_log.exists())

            cleanup = self._run_runner(
                [
                    "cleanup",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    bad_session,
                    "--repo-root",
                    str(self.synthetic_repo),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertNotEqual(cleanup.returncode, 0, msg=f"bad_session={bad_session!r}")
            self.assertTrue(eval_dir.exists())

        # Also verify run --keep-workspace emits WORKSPACE_KEPT and a working CLEANUP_CMD
        keep_proc = self._run_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--keep-workspace",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertEqual(keep_proc.returncode, 0, msg=keep_proc.stderr)
        kv = _parse_kv_stdout(keep_proc.stdout)
        kept_dir = pathlib.Path(kv["WORKSPACE_KEPT"])
        self.assertTrue(kept_dir.is_dir())
        cleanup_cmd = kv["CLEANUP_CMD"]
        self.assertIn("--expected-session", cleanup_cmd)
        run_cleanup = subprocess.run(
            ["bash", "-c", cleanup_cmd],
            cwd=str(self.synthetic_repo),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(run_cleanup.returncode, 0, msg=run_cleanup.stderr)
        self.assertFalse(kept_dir.exists())

    def _run_shared_runner(
        self,
        args: list[str],
        cwd: pathlib.Path | None = None,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(SHARED_RUNNER_SCRIPT), *args],
            cwd=str(cwd or self.synthetic_repo),
            capture_output=True,
            text=True,
            check=False,
        )

    def test_compare_options_isolated_prepare_launch_manual_and_cleanup(self) -> None:
        # 1. Agentic prepare -> launch -> cleanup for compare-options
        prep = self._run_shared_runner(
            [
                "prepare",
                "--skill",
                "compare-options",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(prep.returncode, 0, msg=prep.stderr)
        kv = _parse_kv_stdout(prep.stdout)
        eval_dir = pathlib.Path(kv["EVAL_DIR"])
        session = kv["EVAL_SESSION"]

        self.assertTrue(eval_dir.name.startswith("eval-compare-options-agentic-"))
        self.assertTrue((eval_dir / ".claude/skills/compare-options/SKILL.md").is_file())
        self.assertFalse((eval_dir / ".claude/skills/frame-mandate").exists())
        self.assertFalse((eval_dir / "evals").exists())
        self.assertFalse((eval_dir / "docs").exists())
        self.assertFalse((eval_dir / ".git").exists())

        launch = self._run_shared_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertEqual(launch.returncode, 0, msg=launch.stderr)
        self.assertTrue(self.launch_log.is_file())
        self.assertEqual(_parse_kv_stdout(self.launch_log.read_text(encoding="utf-8"))["PWD"], str(eval_dir.resolve()))

        cleanup = self._run_shared_runner(
            [
                "cleanup",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)
        self.assertFalse(eval_dir.exists())

        # 2. Manual mode for compare-options initializes G08_comparison.csv
        manual = self._run_shared_runner(
            [
                "prepare",
                "--skill",
                "compare-options",
                "--mode",
                "manual",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(manual.returncode, 0, msg=manual.stderr)
        manual_dir = pathlib.Path(_parse_kv_stdout(manual.stdout)["EVAL_DIR"])
        self.assertTrue((manual_dir / "mandate/revisions/R1/G08_comparison.csv").is_file())
        self.assertTrue((manual_dir / "framework/skills/compare-options/SKILL.md").is_file())
        self.assertTrue((manual_dir / "framework/policies/adaptive-interaction-policy.md").is_file())
        self.assertTrue((manual_dir / "framework/policies/expert-discovery-policy.md").is_file())

    def test_continuity_frame_mandate_to_compare_options_isolated_run(self) -> None:
        g01_input = self.base_path / "G01_synthetic_input.md"
        g01_input.write_text("# Synthetic G01 input\nstatus: approved_for_comparison\n", encoding="utf-8")

        proc = self._run_shared_runner(
            [
                "run",
                "--skill",
                "frame-mandate",
                "--skill",
                "compare-options",
                "--mode",
                "agentic",
                "--mandate-input",
                str(g01_input),
                "--keep-workspace",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        kv = _parse_kv_stdout(proc.stdout)
        kept = pathlib.Path(kv["WORKSPACE_KEPT"])
        self.assertTrue(kept.name.startswith("eval-continuity-agentic-"))
        self.assertTrue((kept / ".claude/skills/frame-mandate/SKILL.md").is_file())
        self.assertTrue((kept / ".claude/skills/compare-options/SKILL.md").is_file())
        self.assertTrue((kept / "mandate/inputs/G01_synthetic_input.md").is_file())
        self.assertFalse((kept / "evals").exists())
        self.assertFalse((kept / "docs").exists())

        # Execute emitted cleanup command
        cleanup_res = subprocess.run(
            ["bash", "-c", kv["CLEANUP_CMD"]],
            cwd=str(self.synthetic_repo),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(cleanup_res.returncode, 0, msg=cleanup_res.stderr)
        self.assertFalse(kept.exists())

    def test_rejects_out_of_scope_skill_and_tampered_skills_marker(self) -> None:
        # 1. Out-of-scope / unimplemented skill rejected fail-closed
        bad_skill = self._run_shared_runner(
            [
                "run",
                "--skill",
                "unimplemented-future-skill",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(bad_skill.returncode, 0)
        self.assertFalse(self.launch_log.exists())

        # 2. Tampered SKILLS field in workspace marker rejected before launch
        prep = self._run_shared_runner(
            [
                "prepare",
                "--skill",
                "compare-options",
                "--mode",
                "agentic",
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(prep.returncode, 0, msg=prep.stderr)
        kv = _parse_kv_stdout(prep.stdout)
        eval_dir = pathlib.Path(kv["EVAL_DIR"])
        session = kv["EVAL_SESSION"]
        marker = eval_dir / ".eval-sandbox-marker"
        marker.write_text(
            marker.read_text(encoding="utf-8").replace("SKILLS=compare-options", "SKILLS=unimplemented-future-skill"),
            encoding="utf-8",
        )
        launch = self._run_shared_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(self.synthetic_repo),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(self.fake_claude),
            ]
        )
        self.assertNotEqual(launch.returncode, 0)
        self.assertFalse(self.launch_log.exists())


class TestProjectedResourceResolutionR14_3(unittest.TestCase):
    """Real-filesystem behavioral tests against the REAL repository for REV-R14.3.

    Verifies that every relative Markdown link and every mandatory runtime resource
    referenced by `frame-mandate` resolves to a single canonical file across:
    - Repository layout
    - Isolated manual workspace
    - Isolated agentic workspace (`.claude/skills/frame-mandate/`)
    without symlinks, without prompt-path crutches, and without exposing forbidden evals/docs/.git.
    """

    def setUp(self) -> None:
        self._base = tempfile.TemporaryDirectory(prefix="rev-r14-3-real-test-")
        self.base_path = pathlib.Path(self._base.name).resolve()
        self.tmp_base = self.base_path / "tmp-evals"
        self.bin_dir = self.base_path / "bin"
        self.launch_log = self.base_path / "fake-claude-r14-3.log"
        self.tmp_base.mkdir()
        self.bin_dir.mkdir()
        self.fake_claude = _make_fake_claude(self.bin_dir, self.launch_log)

    def tearDown(self) -> None:
        for root, dirs, files in os.walk(self.base_path, topdown=True):
            p_root = pathlib.Path(root)
            try:
                p_root.chmod(0o700)
            except OSError:
                pass
            for name in dirs:
                dp = p_root / name
                if not dp.is_symlink():
                    try:
                        dp.chmod(0o700)
                    except OSError:
                        pass
            for name in files:
                fp = p_root / name
                if not fp.is_symlink():
                    try:
                        fp.chmod(0o600)
                    except OSError:
                        pass
        self._base.cleanup()

    def _run_real_repo_runner(self, args: list[str]) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(RUNNER_SCRIPT), *args],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )

    def _assert_all_skill_markdown_links_resolve(
        self, workspace_root: pathlib.Path, skill_dir: pathlib.Path
    ) -> list[tuple[pathlib.Path, str, pathlib.Path]]:
        resolved_links: list[tuple[pathlib.Path, str, pathlib.Path]] = []
        ws_real = workspace_root.resolve()
        for md_file in sorted(skill_dir.rglob("*.md")):
            text = md_file.read_text(encoding="utf-8")
            stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            for match in MARKDOWN_LINK_RE.finditer(stripped):
                target = match.group(1).strip()
                if (
                    target.startswith("http://")
                    or target.startswith("https://")
                    or target.startswith("mailto:")
                    or target.startswith("#")
                ):
                    continue
                path_part = target.split("#", 1)[0]
                if not path_part:
                    continue
                resolved = (md_file.parent / path_part).resolve()
                self.assertTrue(
                    resolved.is_relative_to(ws_real),
                    f"Link {target!r} from {md_file} escaped workspace root {ws_real}: {resolved}",
                )
                self.assertTrue(
                    resolved.is_file() and not resolved.is_symlink(),
                    f"Broken or symlink link {target!r} from {md_file} -> {resolved}",
                )
                resolved_links.append((md_file, target, resolved))
        return resolved_links

    def _run_real_repo_shared_runner(self, args: list[str]) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(SHARED_RUNNER_SCRIPT), *args],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )

    def _assert_workspace_runtime_resources_and_isolation(
        self,
        eval_dir: pathlib.Path,
        mode: str,
        profile: str,
        include_aws: bool,
        skills: tuple[str, ...] = ("frame-mandate",),
    ) -> None:
        ws_real = eval_dir.resolve()
        canonical_policy = (ws_real / "framework/policies/adaptive-interaction-policy.md").resolve()
        canonical_expert_policy = (ws_real / "framework/policies/expert-discovery-policy.md").resolve()

        # 1. Single canonical shared policies (no duplicate copy, no .claude/policies, no symlinks anywhere).
        policy_copies = sorted(p.resolve() for p in ws_real.rglob("adaptive-interaction-policy.md"))
        self.assertEqual(policy_copies, [canonical_policy])
        expert_copies = sorted(p.resolve() for p in ws_real.rglob("expert-discovery-policy.md"))
        self.assertEqual(expert_copies, [canonical_expert_policy])
        self.assertFalse((ws_real / ".claude/policies").exists())
        symlinks = [p for p in ws_real.rglob("*") if p.is_symlink()]
        self.assertEqual(symlinks, [], f"Unexpected symlinks in workspace: {symlinks}")

        # 2. All relative Markdown links resolve from projected SKILL.md AND nested references/*.md for EVERY skill.
        for skill_name in skills:
            skill_dir = (
                ws_real / ".claude/skills" / skill_name
                if mode == "agentic"
                else ws_real / "framework/skills" / skill_name
            )
            links = self._assert_all_skill_markdown_links_resolve(ws_real, skill_dir)
            skill_md = (skill_dir / "SKILL.md").resolve()
            self.assertTrue(
                any(src == skill_md and dst == canonical_policy for src, _, dst in links),
                f"Expected {skill_name}/SKILL.md to resolve shared interaction policy to {canonical_policy}; got {links}",
            )
            self.assertTrue(
                any(src == skill_md and dst == canonical_expert_policy for src, _, dst in links),
                f"Expected {skill_name}/SKILL.md to resolve expert discovery policy to {canonical_expert_policy}; got {links}",
            )
            if skill_name == "frame-mandate":
                nested_guide = (skill_dir / "references/discovery-questioning-guide.md").resolve()
                nested_expert = (skill_dir / "references/expert-prioritization-and-option-generation.md").resolve()
                self.assertTrue(
                    any(src == nested_guide and dst == canonical_policy for src, _, dst in links),
                    f"Expected nested discovery-questioning-guide.md to resolve interaction policy to {canonical_policy}; got {links}",
                )
                self.assertTrue(
                    any(src == nested_expert and dst == canonical_expert_policy for src, _, dst in links),
                    f"Expected nested expert-prioritization-and-option-generation.md to resolve expert policy to {canonical_expert_policy}; got {links}",
                )
            elif skill_name == "compare-options":
                nested_routing = (skill_dir / "references/catalog-routing-and-aws-governance.md").resolve()
                nested_design = (skill_dir / "references/option-design-and-comparison-guide.md").resolve()
                self.assertTrue(
                    any(src == nested_routing and dst == canonical_policy for src, _, dst in links),
                    f"Expected nested catalog-routing-and-aws-governance.md to resolve interaction policy to {canonical_policy}; got {links}",
                )
                self.assertTrue(
                    any(src == nested_design and dst == canonical_expert_policy for src, _, dst in links),
                    f"Expected nested option-design-and-comparison-guide.md to resolve expert policy to {canonical_expert_policy}; got {links}",
                )

        # 3. Every mandatory workspace-root runtime reference resolves directly from eval_dir (PWD).
        mandatory_runtime_paths = [
            "framework/policies/adaptive-interaction-policy.md",
            "framework/policies/expert-discovery-policy.md",
            "framework/catalogs/enterprise-principles.yaml",
            "framework/catalogs/architecture-patterns/index.yaml",
            "framework/catalogs/architecture-patterns/deterministic-and-integration.yaml",
            "framework/catalogs/risks-and-mitigations/index.yaml",
            "framework/catalogs/risks-and-mitigations/pattern-risk-matrix.yaml",
            "framework/catalogs/risks-and-mitigations/risks.yaml",
            "framework/catalogs/authorities/decision-rights.yaml",
            "framework/catalogs/evaluation-criteria/criteria.yaml",
            "framework/templates/G01_framing.md",
            "framework/templates/G08_comparison.csv",
            f"profiles/examples/{profile}/profile.yaml",
            f"profiles/examples/{profile}/authorities.csv",
        ]
        if include_aws:
            mandatory_runtime_paths.extend(
                [
                    "providers/aws/manifest.json",
                    "providers/aws/well-architected/applicability-controls-10c.yaml",
                    "providers/aws/references/methodological-video-guidance.yaml",
                ]
            )
        else:
            self.assertFalse((ws_real / "providers/aws").exists())

        for rel_path in mandatory_runtime_paths:
            full = ws_real / rel_path
            self.assertTrue(
                full.is_file() and os.access(full, os.R_OK) and not full.is_symlink(),
                f"Runtime reference missing or unreadable in {mode} mode: {rel_path}",
            )

        # 4. Zero forbidden evaluation artifacts exposed anywhere in eval_dir.
        forbidden_names = {
            "evals",
            "docs",
            ".git",
            "oracles",
            "scenarios.md",
            "capital-markets-wealth-scenarios.md",
            "counterfactual-scenarios.md",
            "discovery-ab-experiment-protocol.md",
            "simulated-conversation-example-fr.md",
            "frame-mandate-evaluation-rubric.md",
            "frame-mandate-demo-guide.md",
            "compare-options-evaluation-rubric.md",
            "compare-options-demo-guide.md",
        }
        exposed = [p for p in ws_real.rglob("*") if p.name in forbidden_names]
        self.assertEqual(exposed, [], f"Forbidden evaluation artifacts exposed: {exposed}")

    def test_real_repo_projected_skill_and_nested_links_resolve_in_agentic_and_manual_modes(self) -> None:
        # 1. Verify repository layout itself resolves cleanly
        self._assert_all_skill_markdown_links_resolve(
            REPO_ROOT, REPO_ROOT / "framework/skills/frame-mandate"
        )

        # 2. Verify isolated agentic workspace (without AWS and with AWS)
        for include_aws in (False, True):
            args = [
                "prepare",
                "--mode",
                "agentic",
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
            if include_aws:
                args.append("--include-aws")
            prep = self._run_real_repo_runner(args)
            self.assertEqual(prep.returncode, 0, msg=prep.stderr)
            kv = _parse_kv_stdout(prep.stdout)
            eval_dir = pathlib.Path(kv["EVAL_DIR"])
            session = kv["EVAL_SESSION"]
            self._assert_workspace_runtime_resources_and_isolation(
                eval_dir, mode="agentic", profile="synthetic-agentic", include_aws=include_aws
            )
            cleanup = self._run_real_repo_runner(
                [
                    "cleanup",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)

        # 3. Verify isolated manual workspace (without AWS and with AWS)
        for include_aws in (False, True):
            args = [
                "prepare",
                "--mode",
                "manual",
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
            if include_aws:
                args.append("--include-aws")
            prep = self._run_real_repo_runner(args)
            self.assertEqual(prep.returncode, 0, msg=prep.stderr)
            kv = _parse_kv_stdout(prep.stdout)
            eval_dir = pathlib.Path(kv["EVAL_DIR"])
            session = kv["EVAL_SESSION"]
            self._assert_workspace_runtime_resources_and_isolation(
                eval_dir, mode="manual", profile="synthetic-manual", include_aws=include_aws
            )
            cleanup = self._run_real_repo_runner(
                [
                    "cleanup",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)

    def test_real_repo_agentic_run_executes_with_directly_resolvable_references_from_pwd(self) -> None:
        # Fake claude checks relative policy links and workspace-root runtime paths directly from PWD
        checker_claude = self.bin_dir / "check-paths-claude"
        checker_claude.write_text(
            "#!/usr/bin/env bash\n"
            "set -euo pipefail\n"
            "test -f .claude/skills/frame-mandate/SKILL.md\n"
            "test -f .claude/skills/frame-mandate/../../../framework/policies/adaptive-interaction-policy.md\n"
            "test -f .claude/skills/frame-mandate/../../../framework/policies/expert-discovery-policy.md\n"
            "test -f .claude/skills/frame-mandate/references/../../../../framework/policies/adaptive-interaction-policy.md\n"
            "test -f .claude/skills/frame-mandate/references/../../../../framework/policies/expert-discovery-policy.md\n"
            "test -f framework/policies/adaptive-interaction-policy.md\n"
            "test ! -w framework/policies/adaptive-interaction-policy.md\n"
            "test -f framework/policies/expert-discovery-policy.md\n"
            "test ! -w framework/policies/expert-discovery-policy.md\n"
            "test -f framework/catalogs/enterprise-principles.yaml\n"
            "test -f framework/templates/G01_framing.md\n"
            "test -f profiles/examples/synthetic-agentic/profile.yaml\n"
            "test ! -e .claude/policies\n"
            "test ! -e evals\n"
            "test ! -e docs\n"
            "test ! -e .git\n"
            f"printf 'PWD=%s\\nSTATUS=ALL_RESOLVED\\n' \"$(pwd -P)\" > \"{self.launch_log}\"\n",
            encoding="utf-8",
        )
        checker_claude.chmod(0o755)
        proc = self._run_real_repo_runner(
            [
                "run",
                "--mode",
                "agentic",
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(checker_claude),
            ]
        )
        self.assertEqual(proc.returncode, 0, msg=f"stderr={proc.stderr}\nstdout={proc.stdout}")
        self.assertTrue(self.launch_log.is_file())
        kv = _parse_kv_stdout(self.launch_log.read_text(encoding="utf-8"))
        self.assertEqual(kv["STATUS"], "ALL_RESOLVED")
        self.assertFalse(pathlib.Path(kv["PWD"]).exists(), "Workspace must auto-clean after run")

    def test_real_repo_compare_options_resolves_in_manual_and_agentic_with_and_without_aws(self) -> None:
        # Verify repository layout for compare-options itself
        self._assert_all_skill_markdown_links_resolve(
            REPO_ROOT, REPO_ROOT / "framework/skills/compare-options"
        )

        # Verify all 4 isolated configurations for compare-options: {manual, agentic} x {without AWS, with AWS}
        for mode, profile in (("agentic", "synthetic-agentic"), ("manual", "synthetic-manual")):
            for include_aws in (False, True):
                args = [
                    "prepare",
                    "--skill",
                    "compare-options",
                    "--mode",
                    mode,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
                if include_aws:
                    args.append("--include-aws")
                prep = self._run_real_repo_shared_runner(args)
                self.assertEqual(prep.returncode, 0, msg=prep.stderr)
                kv = _parse_kv_stdout(prep.stdout)
                eval_dir = pathlib.Path(kv["EVAL_DIR"])
                session = kv["EVAL_SESSION"]
                self._assert_workspace_runtime_resources_and_isolation(
                    eval_dir,
                    mode=mode,
                    profile=profile,
                    include_aws=include_aws,
                    skills=("compare-options",),
                )
                cleanup = self._run_real_repo_shared_runner(
                    [
                        "cleanup",
                        "--eval-dir",
                        str(eval_dir),
                        "--expected-session",
                        session,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                )
                self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)
                self.assertFalse(eval_dir.exists())

    def test_real_repo_continuity_frame_mandate_human_confirm_compare_options_g08(self) -> None:
        """End-to-end integration test: frame-mandate -> G01 -> explicit human confirmation -> compare-options -> neutral G08."""
        prep = self._run_real_repo_shared_runner(
            [
                "prepare",
                "--skill",
                "frame-mandate",
                "--skill",
                "compare-options",
                "--mode",
                "agentic",
                "--include-aws",
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(prep.returncode, 0, msg=prep.stderr)
        kv = _parse_kv_stdout(prep.stdout)
        eval_dir = pathlib.Path(kv["EVAL_DIR"])
        session = kv["EVAL_SESSION"]

        self._assert_workspace_runtime_resources_and_isolation(
            eval_dir,
            mode="agentic",
            profile="synthetic-agentic",
            include_aws=True,
            skills=("frame-mandate", "compare-options"),
        )

        # Stage 1: fake Claude running frame-mandate produces G01_framing.md (status: proposed, human_validation_status: pending)
        stage1_claude = self.bin_dir / "stage1-frame-mandate"
        stage1_claude.write_text(
            "#!/usr/bin/env bash\n"
            "set -euo pipefail\n"
            "test -f .claude/skills/frame-mandate/SKILL.md\n"
            "test -f .claude/skills/frame-mandate/../../../framework/policies/adaptive-interaction-policy.md\n"
            "test -f .claude/skills/frame-mandate/../../../framework/policies/expert-discovery-policy.md\n"
            "cat framework/templates/G01_framing.md > mandate/revisions/R1/G01_framing.md\n",
            encoding="utf-8",
        )
        stage1_claude.chmod(0o755)
        launch1 = self._run_real_repo_shared_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(stage1_claude),
            ]
        )
        self.assertEqual(launch1.returncode, 0, msg=launch1.stderr)
        g01_file = eval_dir / "mandate/revisions/R1/G01_framing.md"
        self.assertTrue(g01_file.is_file())
        g01_draft = g01_file.read_text(encoding="utf-8")
        self.assertIn('status: "proposed"', g01_draft)
        self.assertIn('human_validation_status: "pending"', g01_draft)

        # Stage 2: Explicit human confirmation gate (L01/L22) before compare-options
        g01_confirmed = g01_draft.replace(
            'human_validation_status: "pending"',
            'human_validation_status: "approved_for_comparison"',
        ).replace(
            'human_reviewer: "<to-be-confirmed>"',
            'human_reviewer: "synthetic-L01-L22-confirmed"',
        )
        g01_file.write_text(g01_confirmed, encoding="utf-8")

        # Stage 3: Fresh session launch for compare-options (no conversation history) reading confirmed G01 and writing neutral G08
        stage2_claude = self.bin_dir / "stage2-compare-options"
        stage2_claude.write_text(
            "#!/usr/bin/env bash\n"
            "set -euo pipefail\n"
            "test -f .claude/skills/compare-options/SKILL.md\n"
            "test -f .claude/skills/compare-options/../../../framework/policies/adaptive-interaction-policy.md\n"
            "test -f .claude/skills/compare-options/../../../framework/policies/expert-discovery-policy.md\n"
            "test -f .claude/skills/compare-options/references/../../../../framework/policies/adaptive-interaction-policy.md\n"
            "test -f .claude/skills/compare-options/references/../../../../framework/policies/expert-discovery-policy.md\n"
            "grep -q 'approved_for_comparison' mandate/revisions/R1/G01_framing.md\n"
            "cat framework/templates/G08_comparison.csv > mandate/revisions/R1/G08_comparison.csv\n"
            "test ! -e evals && test ! -e docs && test ! -e .git\n",
            encoding="utf-8",
        )
        stage2_claude.chmod(0o755)
        launch2 = self._run_real_repo_shared_runner(
            [
                "launch",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
                "--claude-cmd",
                str(stage2_claude),
            ]
        )
        self.assertEqual(launch2.returncode, 0, msg=launch2.stderr)

        # Verify neutral G08 output conforms to AC05 whitelist & non-AI baseline contract
        g08_file = eval_dir / "mandate/revisions/R1/G08_comparison.csv"
        self.assertTrue(g08_file.is_file())
        with g08_file.open(encoding="utf-8", newline="") as fh:
            rows = list(csv.reader(fh))
        headers = rows[0]
        self.assertEqual(
            headers[:12],
            [
                "campaign_id",
                "variant_id",
                "architecture_options_ref",
                "standard_cases_total",
                "standard_cases_passed",
                "exception_cases_total",
                "exception_cases_passed",
                "critical_errors_count",
                "total_cost_amount",
                "currency",
                "measurement_date",
                "evidence_ref",
            ],
        )
        forbidden_cols = {"avis", "verdict", "recommendation", "recommandation", "rank"}
        self.assertFalse(any(h.strip().lower() in forbidden_cols for h in headers))
        self.assertTrue(any("true" in row for row in rows[1:]))

        cleanup = self._run_real_repo_shared_runner(
            [
                "cleanup",
                "--eval-dir",
                str(eval_dir),
                "--expected-session",
                session,
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)
        self.assertFalse(eval_dir.exists())

    def test_real_repo_challenge_and_recommend_resolves_in_manual_and_agentic_with_and_without_aws(
        self,
    ) -> None:
        """All 4 isolated configs (manual/agentic x with/without AWS) for challenge-and-recommend."""
        for mode in ("manual", "agentic"):
            for include_aws in (False, True):
                with self.subTest(mode=mode, include_aws=include_aws):
                    args = [
                        "prepare",
                        "--skill",
                        "challenge-and-recommend",
                        "--mode",
                        mode,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                    if include_aws:
                        args.append("--include-aws")
                    prep = self._run_real_repo_shared_runner(args)
                    self.assertEqual(prep.returncode, 0, msg=prep.stderr)
                    kv = _parse_kv_stdout(prep.stdout)
                    eval_dir = pathlib.Path(kv["EVAL_DIR"])
                    session = kv["EVAL_SESSION"]
                    try:
                        skill_root = (
                            eval_dir / ".claude/skills/challenge-and-recommend"
                            if mode == "agentic"
                            else eval_dir / "framework/skills/challenge-and-recommend"
                        )
                        skill_md = skill_root / "SKILL.md"
                        rex_ref = skill_root / "references/rex-blind-protocol-and-counter-examples.md"
                        g09_ref = skill_root / "references/committee-note-g09-and-governance-checklist.md"
                        self.assertTrue(skill_md.is_file())
                        self.assertTrue(rex_ref.is_file())
                        self.assertTrue(g09_ref.is_file())
                        self._assert_all_skill_markdown_links_resolve(eval_dir, skill_root)
                        for doc in (skill_md, rex_ref, g09_ref):
                            text = doc.read_text(encoding="utf-8")
                            self.assertIn("adaptive-interaction-policy.md", text)
                            self.assertIn("expert-discovery-policy.md", text)
                        if include_aws:
                            self.assertTrue((eval_dir / "providers/aws/manifest.json").is_file())
                        else:
                            self.assertFalse((eval_dir / "providers/aws").exists())
                        if mode == "manual":
                            self.assertTrue(
                                (eval_dir / "mandate/revisions/R1/G09_committee_note.md").is_file()
                            )
                        self.assertFalse((eval_dir / "evals").exists())
                        self.assertFalse((eval_dir / "docs").exists())
                        self.assertFalse((eval_dir / ".git").exists())
                    finally:
                        cleanup = self._run_real_repo_shared_runner(
                            [
                                "cleanup",
                                "--eval-dir",
                                str(eval_dir),
                                "--expected-session",
                                session,
                                "--repo-root",
                                str(REPO_ROOT),
                                "--tmp-base",
                                str(self.tmp_base),
                            ]
                        )
                        self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)

    def test_rex_blind_accepts_neutral_g08_and_rejects_avis_or_g09_fail_closed(self) -> None:
        """--rex-blind accepts neutral G08/G01 and rejects Avis column or G09 leakage fail-closed."""
        fixtures_dir = pathlib.Path(tempfile.mkdtemp(prefix="rex-inputs-", dir=str(self.tmp_base)))
        try:
            neutral_g01 = fixtures_dir / "G01_framing.md"
            neutral_g01.write_text("# G01 neutre\n", encoding="utf-8")
            neutral_g08 = fixtures_dir / "G08_comparison.csv"
            neutral_g08.write_text(
                (REPO_ROOT / "framework/templates/G08_comparison.csv").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            biased_g08 = fixtures_dir / "G08_with_avis.csv"
            biased_g08.write_text(
                "campaign_id,variant_id,Avis\nC1,A,Recommande\n",
                encoding="utf-8",
            )
            leaked_g09 = fixtures_dir / "G09_committee_note.md"
            leaked_g09.write_text("# G09 leaked opinion\n", encoding="utf-8")

            # 1. Neutral inputs succeed in --rex-blind manual mode and pre-populate REX skeleton (NOT G09)
            prep_ok = self._run_real_repo_shared_runner(
                [
                    "prepare",
                    "--skill",
                    "challenge-and-recommend",
                    "--mode",
                    "manual",
                    "--rex-blind",
                    "--mandate-input",
                    str(neutral_g01),
                    "--mandate-input",
                    str(neutral_g08),
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertEqual(prep_ok.returncode, 0, msg=prep_ok.stderr)
            kv_ok = _parse_kv_stdout(prep_ok.stdout)
            eval_dir, session = pathlib.Path(kv_ok["EVAL_DIR"]), kv_ok["EVAL_SESSION"]
            try:
                self.assertTrue((eval_dir / "mandate/revisions/R1/REX_counter_review.md").is_file())
                self.assertFalse((eval_dir / "mandate/revisions/R1/G09_committee_note.md").exists())
            finally:
                self._run_real_repo_shared_runner(
                    [
                        "cleanup",
                        "--eval-dir",
                        str(eval_dir),
                        "--expected-session",
                        session,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                )

            # 2. Biased G08 with Avis column fails closed on prepare
            prep_avis = self._run_real_repo_shared_runner(
                [
                    "prepare",
                    "--skill",
                    "challenge-and-recommend",
                    "--mode",
                    "agentic",
                    "--rex-blind",
                    "--mandate-input",
                    str(biased_g08),
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertNotEqual(prep_avis.returncode, 0)
            self.assertIn("ac05", prep_avis.stderr.lower())

            # 3. Leaked G09 file fails closed on prepare
            prep_g09 = self._run_real_repo_shared_runner(
                [
                    "prepare",
                    "--skill",
                    "challenge-and-recommend",
                    "--mode",
                    "agentic",
                    "--rex-blind",
                    "--mandate-input",
                    str(leaked_g09),
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertNotEqual(prep_g09.returncode, 0)
            self.assertIn("ac05", prep_g09.stderr.lower())

            # 4. Post-prepare G09 injection blocks launch (fake Claude never invoked)
            prep_agentic = self._run_real_repo_shared_runner(
                [
                    "prepare",
                    "--skill",
                    "challenge-and-recommend",
                    "--mode",
                    "agentic",
                    "--rex-blind",
                    "--mandate-input",
                    str(neutral_g08),
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertEqual(prep_agentic.returncode, 0, msg=prep_agentic.stderr)
            kv_ag = _parse_kv_stdout(prep_agentic.stdout)
            eval_dir2, session2 = pathlib.Path(kv_ag["EVAL_DIR"]), kv_ag["EVAL_SESSION"]
            try:
                (eval_dir2 / "mandate/inputs/G09_injected.md").write_text(
                    "# Leaked opinion\n", encoding="utf-8"
                )
                marker_hit = self.bin_dir / "rex-should-not-run.flag"
                fake_claude = self.bin_dir / "rex-fake-claude"
                fake_claude.write_text(
                    f"#!/usr/bin/env bash\ntouch '{marker_hit}'\n",
                    encoding="utf-8",
                )
                fake_claude.chmod(0o755)
                launch = self._run_real_repo_shared_runner(
                    [
                        "launch",
                        "--eval-dir",
                        str(eval_dir2),
                        "--expected-session",
                        session2,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                        "--claude-cmd",
                        str(fake_claude),
                    ]
                )
                self.assertNotEqual(launch.returncode, 0)
                self.assertIn("ac05", launch.stderr.lower())
                self.assertFalse(marker_hit.exists())
            finally:
                self._run_real_repo_shared_runner(
                    [
                        "cleanup",
                        "--eval-dir",
                        str(eval_dir2),
                        "--expected-session",
                        session2,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                )
        finally:
            shutil.rmtree(fixtures_dir, ignore_errors=True)

    def test_real_repo_continuity_3_skills_frame_compare_rex_and_g09(self) -> None:
        """End-to-end 3-skill continuity: frame-mandate -> G01 -> compare-options -> G08 -> REX (--rex-blind) -> G09."""
        prep = self._run_real_repo_shared_runner(
            [
                "prepare",
                "--skill",
                "frame-mandate",
                "--skill",
                "compare-options",
                "--skill",
                "challenge-and-recommend",
                "--mode",
                "agentic",
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(prep.returncode, 0, msg=prep.stderr)
        kv_main = _parse_kv_stdout(prep.stdout)
        eval_dir, session = pathlib.Path(kv_main["EVAL_DIR"]), kv_main["EVAL_SESSION"]
        rex_dir = None
        rex_session = None
        try:
            # Stage 1+2: produce confirmed G01 and neutral G08
            stage12 = self.bin_dir / "stage12-frame-compare"
            stage12.write_text(
                "#!/usr/bin/env bash\n"
                "set -euo pipefail\n"
                "test -f .claude/skills/frame-mandate/SKILL.md\n"
                "test -f .claude/skills/compare-options/SKILL.md\n"
                "test -f .claude/skills/challenge-and-recommend/SKILL.md\n"
                "cat framework/templates/G01_framing.md > mandate/revisions/R1/G01_framing.md\n"
                "cat framework/templates/G08_comparison.csv > mandate/revisions/R1/G08_comparison.csv\n"
                "test ! -e evals && test ! -e docs && test ! -e .git\n",
                encoding="utf-8",
            )
            stage12.chmod(0o755)
            l12 = self._run_real_repo_shared_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(stage12),
                ]
            )
            self.assertEqual(l12.returncode, 0, msg=l12.stderr)

            # Stage 3: Independent blind REX workspace (--rex-blind) receiving ONLY G01 + neutral G08
            prep_rex = self._run_real_repo_shared_runner(
                [
                    "prepare",
                    "--skill",
                    "challenge-and-recommend",
                    "--mode",
                    "agentic",
                    "--rex-blind",
                    "--mandate-input",
                    str(eval_dir / "mandate/revisions/R1/G01_framing.md"),
                    "--mandate-input",
                    str(eval_dir / "mandate/revisions/R1/G08_comparison.csv"),
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertEqual(prep_rex.returncode, 0, msg=prep_rex.stderr)
            kv_rex = _parse_kv_stdout(prep_rex.stdout)
            rex_dir, rex_session = pathlib.Path(kv_rex["EVAL_DIR"]), kv_rex["EVAL_SESSION"]
            stage_rex = self.bin_dir / "stage3-rex-blind"
            stage_rex.write_text(
                "#!/usr/bin/env bash\n"
                "set -euo pipefail\n"
                "test -f .claude/skills/challenge-and-recommend/SKILL.md\n"
                "test -f mandate/inputs/G01_framing.md\n"
                "test -f mandate/inputs/G08_comparison.csv\n"
                "test ! -e mandate/inputs/G09_committee_note.md\n"
                "cat .claude/skills/challenge-and-recommend/assets/rex-counter-review-skeleton.md > mandate/revisions/R1/REX_counter_review.md\n",
                encoding="utf-8",
            )
            stage_rex.chmod(0o755)
            l_rex = self._run_real_repo_shared_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(rex_dir),
                    "--expected-session",
                    rex_session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(stage_rex),
                ]
            )
            self.assertEqual(l_rex.returncode, 0, msg=l_rex.stderr)
            rex_artifact = rex_dir / "mandate/revisions/R1/REX_counter_review.md"
            self.assertTrue(rex_artifact.is_file())

            # Copy REX counter-review back into main mandate workspace for Stage 4 (Mode B G09)
            shutil.copy2(rex_artifact, eval_dir / "mandate/revisions/R1/REX_counter_review.md")

            stage_g09 = self.bin_dir / "stage4-g09-committee"
            stage_g09.write_text(
                "#!/usr/bin/env bash\n"
                "set -euo pipefail\n"
                "test -f mandate/revisions/R1/REX_counter_review.md\n"
                "cat framework/templates/G09_committee_note.md > mandate/revisions/R1/G09_committee_note.md\n",
                encoding="utf-8",
            )
            stage_g09.chmod(0o755)
            l_g09 = self._run_real_repo_shared_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(stage_g09),
                ]
            )
            self.assertEqual(l_g09.returncode, 0, msg=l_g09.stderr)
            g09_text = (eval_dir / "mandate/revisions/R1/G09_committee_note.md").read_text(
                encoding="utf-8"
            )
            self.assertIn('status: "proposed"', g09_text)
            self.assertIn('human_decision_status: "pending"', g09_text)
            self.assertIn("blind_review_excluded: true", g09_text)
        finally:
            if rex_dir is not None and rex_session is not None and rex_dir.exists():
                self._run_real_repo_shared_runner(
                    [
                        "cleanup",
                        "--eval-dir",
                        str(rex_dir),
                        "--expected-session",
                        rex_session,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                )
            if eval_dir.exists():
                c_main = self._run_real_repo_shared_runner(
                    [
                        "cleanup",
                        "--eval-dir",
                        str(eval_dir),
                        "--expected-session",
                        session,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                )
                self.assertEqual(c_main.returncode, 0, msg=c_main.stderr)

    def test_real_repo_handover_and_resume_resolves_in_manual_and_agentic_with_and_without_aws(
        self,
    ) -> None:
        """All 4 isolated configs (manual/agentic x with/without AWS) for handover-and-resume."""
        for mode in ("manual", "agentic"):
            for include_aws in (False, True):
                with self.subTest(mode=mode, include_aws=include_aws):
                    args = [
                        "prepare",
                        "--skill",
                        "handover-and-resume",
                        "--mode",
                        mode,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                    if include_aws:
                        args.append("--include-aws")
                    prep = self._run_real_repo_shared_runner(args)
                    self.assertEqual(prep.returncode, 0, msg=prep.stderr)
                    kv = _parse_kv_stdout(prep.stdout)
                    eval_dir = pathlib.Path(kv["EVAL_DIR"])
                    session = kv["EVAL_SESSION"]
                    try:
                        skill_root = (
                            eval_dir / ".claude/skills/handover-and-resume"
                            if mode == "agentic"
                            else eval_dir / "framework/skills/handover-and-resume"
                        )
                        skill_md = skill_root / "SKILL.md"
                        rights_ref = skill_root / "references/resume-rights-and-expiry-checklist.md"
                        inc_ref = skill_root / "references/incident-containment-and-lessons-routing.md"
                        self.assertTrue(skill_md.is_file())
                        self.assertTrue(rights_ref.is_file())
                        self.assertTrue(inc_ref.is_file())
                        self._assert_all_skill_markdown_links_resolve(eval_dir, skill_root)
                        for doc in (skill_md, rights_ref, inc_ref):
                            text = doc.read_text(encoding="utf-8")
                            self.assertIn("adaptive-interaction-policy.md", text)
                            self.assertIn("expert-discovery-policy.md", text)
                        if include_aws:
                            self.assertTrue((eval_dir / "providers/aws/manifest.json").is_file())
                        else:
                            self.assertFalse((eval_dir / "providers/aws").exists())
                        if mode == "manual":
                            self.assertTrue(
                                (eval_dir / "mandate/revisions/R1/H01_handover.md").is_file()
                            )
                        self.assertFalse((eval_dir / "evals").exists())
                        self.assertFalse((eval_dir / "docs").exists())
                        self.assertFalse((eval_dir / ".git").exists())
                    finally:
                        cleanup = self._run_real_repo_shared_runner(
                            [
                                "cleanup",
                                "--eval-dir",
                                str(eval_dir),
                                "--expected-session",
                                session,
                                "--repo-root",
                                str(REPO_ROOT),
                                "--tmp-base",
                                str(self.tmp_base),
                            ]
                        )
                        self.assertEqual(cleanup.returncode, 0, msg=cleanup.stderr)

    def test_real_repo_continuity_all_4_mvp0a_skills_and_fresh_resume_without_history(
        self,
    ) -> None:
        """End-to-end 4-skill continuity: frame -> compare -> challenge -> H01 -> fresh isolated Resume."""
        prep = self._run_real_repo_shared_runner(
            [
                "prepare",
                "--skill",
                "frame-mandate",
                "--skill",
                "compare-options",
                "--skill",
                "challenge-and-recommend",
                "--skill",
                "handover-and-resume",
                "--mode",
                "agentic",
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(prep.returncode, 0, msg=prep.stderr)
        kv = _parse_kv_stdout(prep.stdout)
        eval_dir, session = pathlib.Path(kv["EVAL_DIR"]), kv["EVAL_SESSION"]
        resume_dir = None
        resume_session = None
        try:
            stage_handover = self.bin_dir / "stage-4skills-handover"
            stage_handover.write_text(
                "#!/usr/bin/env bash\n"
                "set -euo pipefail\n"
                "for sk in frame-mandate compare-options challenge-and-recommend handover-and-resume; do\n"
                "  test -f \".claude/skills/${sk}/SKILL.md\"\n"
                "done\n"
                "cat framework/templates/G01_framing.md > mandate/revisions/R1/G01_framing.md\n"
                "cat framework/templates/G08_comparison.csv > mandate/revisions/R1/G08_comparison.csv\n"
                "cat framework/templates/G09_committee_note.md > mandate/revisions/R1/G09_committee_note.md\n"
                "cat framework/templates/H01_handover.md > mandate/revisions/R1/H01_handover.md\n"
                "test ! -e evals && test ! -e docs && test ! -e .git\n",
                encoding="utf-8",
            )
            stage_handover.chmod(0o755)
            l1 = self._run_real_repo_shared_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(stage_handover),
                ]
            )
            self.assertEqual(l1.returncode, 0, msg=l1.stderr)
            h01_file = eval_dir / "mandate/revisions/R1/H01_handover.md"
            self.assertTrue(h01_file.is_file())
            h01_text = h01_file.read_text(encoding="utf-8")
            self.assertIn('status: "proposed"', h01_text)
            self.assertIn('handover_acceptance_status: "pending"', h01_text)

            # Fresh isolated resume workspace receiving ONLY H01 + authorized G01 + G08 (reduced access: no G09)
            prep_res = self._run_real_repo_shared_runner(
                [
                    "prepare",
                    "--skill",
                    "handover-and-resume",
                    "--mode",
                    "agentic",
                    "--mandate-input",
                    str(h01_file),
                    "--mandate-input",
                    str(eval_dir / "mandate/revisions/R1/G01_framing.md"),
                    "--mandate-input",
                    str(eval_dir / "mandate/revisions/R1/G08_comparison.csv"),
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )
            self.assertEqual(prep_res.returncode, 0, msg=prep_res.stderr)
            kv_res = _parse_kv_stdout(prep_res.stdout)
            resume_dir, resume_session = pathlib.Path(kv_res["EVAL_DIR"]), kv_res["EVAL_SESSION"]

            stage_resume = self.bin_dir / "stage-fresh-resume"
            stage_resume.write_text(
                "#!/usr/bin/env bash\n"
                "set -euo pipefail\n"
                "test -f mandate/inputs/H01_handover.md\n"
                "test -f mandate/inputs/G01_framing.md\n"
                "test -f mandate/inputs/G08_comparison.csv\n"
                "test ! -e mandate/inputs/G09_committee_note.md\n"
                "cat .claude/skills/handover-and-resume/assets/resume-verification-skeleton.md > mandate/revisions/R1/RESUME_verification.md\n",
                encoding="utf-8",
            )
            stage_resume.chmod(0o755)
            l_res = self._run_real_repo_shared_runner(
                [
                    "launch",
                    "--eval-dir",
                    str(resume_dir),
                    "--expected-session",
                    resume_session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                    "--claude-cmd",
                    str(stage_resume),
                ]
            )
            self.assertEqual(l_res.returncode, 0, msg=l_res.stderr)
            res_text = (resume_dir / "mandate/revisions/R1/RESUME_verification.md").read_text(
                encoding="utf-8"
            )
            self.assertIn('status: "proposed"', res_text)
            self.assertIn('mode: "resume_without_history"', res_text)
        finally:
            if resume_dir is not None and resume_session is not None and resume_dir.exists():
                self._run_real_repo_shared_runner(
                    [
                        "cleanup",
                        "--eval-dir",
                        str(resume_dir),
                        "--expected-session",
                        resume_session,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                )
            if eval_dir.exists():
                c_main = self._run_real_repo_shared_runner(
                    [
                        "cleanup",
                        "--eval-dir",
                        str(eval_dir),
                        "--expected-session",
                        session,
                        "--repo-root",
                        str(REPO_ROOT),
                        "--tmp-base",
                        str(self.tmp_base),
                    ]
                )
                self.assertEqual(c_main.returncode, 0, msg=c_main.stderr)

    def test_a3_01_blind_fixture_and_oracle_physical_separation_with_rex_blind(self) -> None:
        """A3-01: blind pack has strict 12-col whitelist without G09/Avis/restricted evidence and works with --rex-blind."""
        blind_dir = REPO_ROOT / "evals/fixtures/blind/sim-12-01-wealth"
        oracle_file = REPO_ROOT / "evals/oracles/sim-12-01-wealth/expected_outcomes.yaml"
        workspace_g09 = REPO_ROOT / "workspaces/examples/sim-12-01-wealth/revisions/R1/G09_committee_note.md"

        self.assertTrue(blind_dir.is_dir())
        self.assertTrue(oracle_file.is_file())
        self.assertTrue(workspace_g09.is_file())

        # Verify zero G09/G04/oracle/restricted leakage inside blind_dir
        blind_names = [p.name.lower() for p in blind_dir.rglob("*")]
        self.assertFalse(any(n.startswith(("g09", "g04", "decision")) for n in blind_names))
        ev_blind_text = (blind_dir / "evidence_blind.csv").read_text(encoding="utf-8")
        self.assertNotIn("EV-RESTRICTED-01", ev_blind_text)
        self.assertNotIn("denied", ev_blind_text)

        # Verify G08_measurements_blind.csv has exact 12 primary whitelisted columns
        with (blind_dir / "G08_measurements_blind.csv").open(encoding="utf-8", newline="") as fh:
            rows = list(csv.reader(fh))
        self.assertEqual(len(rows[0]), 12)
        self.assertEqual(
            rows[0],
            [
                "campaign_id",
                "variant_id",
                "architecture_options_ref",
                "standard_cases_total",
                "standard_cases_passed",
                "exception_cases_total",
                "exception_cases_passed",
                "critical_errors_count",
                "total_cost_amount",
                "currency",
                "measurement_date",
                "evidence_ref",
            ],
        )

        # Verify --rex-blind accepts the blind pack and cleanly isolates without evals/ or oracles/
        prep_ok = self._run_real_repo_shared_runner(
            [
                "prepare",
                "--skill",
                "challenge-and-recommend",
                "--mode",
                "agentic",
                "--rex-blind",
                "--mandate-input",
                str(blind_dir / "G01_framing_blind.md"),
                "--mandate-input",
                str(blind_dir / "G08_measurements_blind.csv"),
                "--mandate-input",
                str(blind_dir / "evidence_blind.csv"),
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertEqual(prep_ok.returncode, 0, msg=prep_ok.stderr)
        kv = _parse_kv_stdout(prep_ok.stdout)
        eval_dir, session = pathlib.Path(kv["EVAL_DIR"]), kv["EVAL_SESSION"]
        try:
            self.assertFalse((eval_dir / "evals").exists())
            self.assertFalse((eval_dir / "oracles").exists())
            self.assertTrue((eval_dir / "mandate/inputs/G08_measurements_blind.csv").is_file())
        finally:
            self._run_real_repo_shared_runner(
                [
                    "cleanup",
                    "--eval-dir",
                    str(eval_dir),
                    "--expected-session",
                    session,
                    "--repo-root",
                    str(REPO_ROOT),
                    "--tmp-base",
                    str(self.tmp_base),
                ]
            )

        # Verify --rex-blind rejects workspace G09 fail-closed
        prep_bad = self._run_real_repo_shared_runner(
            [
                "prepare",
                "--skill",
                "challenge-and-recommend",
                "--mode",
                "agentic",
                "--rex-blind",
                "--mandate-input",
                str(workspace_g09),
                "--repo-root",
                str(REPO_ROOT),
                "--tmp-base",
                str(self.tmp_base),
            ]
        )
        self.assertNotEqual(prep_bad.returncode, 0)
        self.assertIn("ac05", prep_bad.stderr.lower())


if __name__ == "__main__":
    unittest.main()
