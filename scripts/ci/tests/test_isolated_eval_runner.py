#!/usr/bin/env python3
"""Real-shell regression tests for evals/human-protocols/run-isolated-frame-mandate-eval.sh (REV-R12.1).

All tests execute the single testable shell runner directly against temporary
synthetic repositories and a fake `claude` executable — never invoking a real
model and never mutating the real repository.
"""

from __future__ import annotations

import os
import pathlib
import shutil
import stat
import subprocess
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
RUNNER_SCRIPT = REPO_ROOT / "evals/human-protocols/run-isolated-frame-mandate-eval.sh"
SHARED_RUNNER_SCRIPT = REPO_ROOT / "evals/human-protocols/run-isolated-skill-eval.sh"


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
        "framework/skills/frame-mandate/references/context-loading-and-catalog-routing.md": "# routing\n",
        "framework/skills/frame-mandate/references/evidence-and-framing-checklist.md": "# checklist\n",
        "framework/skills/frame-mandate/assets/discovery-output-skeleton.md": "# skeleton\n",
        "framework/skills/compare-options/SKILL.md": "---\nname: compare-options\ndescription: synthetic\n---\n",
        "framework/skills/compare-options/references/catalog-routing-and-aws-governance.md": "# routing\n",
        "framework/skills/compare-options/references/option-design-and-comparison-guide.md": "# comparison\n",
        "framework/skills/compare-options/references/g08-neutrality-and-evidence-checklist.md": "# checklist\n",
        "framework/skills/compare-options/assets/comparison-dossier-skeleton.md": "# dossier\n",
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

        # Mandatory whitelisted resources exist; forbidden paths and optional AWS pack absent.
        self.assertTrue((eval_dir / ".claude/skills/frame-mandate/SKILL.md").is_file())
        self.assertTrue((eval_dir / "context/framework/templates/G01_framing.md").is_file())
        self.assertTrue((eval_dir / "context/profiles/examples/synthetic-agentic/profile.yaml").is_file())
        self.assertFalse((eval_dir / "evals").exists())
        self.assertFalse((eval_dir / "docs").exists())
        self.assertFalse((eval_dir / ".git").exists())
        self.assertFalse((eval_dir / "context/providers/aws").exists())

        # Read-only permissions applied to copied context and skills.
        for ro_file in (
            eval_dir / "context/framework/templates/G01_framing.md",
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
        self.assertTrue((manual_dir / "context/profiles/examples/synthetic-manual/profile.yaml").is_file())

        aws_dir, _ = self._prepare_agentic(extra_args=["--include-aws"])
        self.assertTrue((aws_dir / "context/providers/aws/manifest.json").is_file())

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
        self.assertTrue((manual_dir / "context/framework/skills/compare-options/SKILL.md").is_file())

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
                "challenge-and-recommend",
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
            marker.read_text(encoding="utf-8").replace("SKILLS=compare-options", "SKILLS=challenge-and-recommend"),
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


if __name__ == "__main__":
    unittest.main()
