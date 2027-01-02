#!/usr/bin/env python3
"""Negative and mutation-based regression tests for scripts/ci/validate_repo.py (R06 & R07).

Every mutation operates strictly on an isolated temporary copy of the
repository artifacts (`tempfile.TemporaryDirectory`) and never touches
the working tree.
"""

from __future__ import annotations

import copy
import csv
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

import yaml

CI_DIR = pathlib.Path(__file__).resolve().parents[1]
REPO_ROOT = CI_DIR.parents[1]
if str(CI_DIR) not in sys.path:
    sys.path.insert(0, str(CI_DIR))

import validate_repo  # noqa: E402


def _make_temp_repo_copy() -> tuple[tempfile.TemporaryDirectory[str], pathlib.Path]:
    tmpdir = tempfile.TemporaryDirectory(prefix="repo-validate-test-")
    dst = pathlib.Path(tmpdir.name)
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache", ".mypy_cache")
    for rel in (
        "framework",
        "profiles",
        "providers",
        "evals",
        ".github",
        "scripts",
        "src",
        "adapters",
        "workspaces",
        "tests",
    ):
        shutil.copytree(REPO_ROOT / rel, dst / rel, ignore=ignore)
    shutil.copytree(REPO_ROOT / "docs" / "architecture", dst / "docs" / "architecture")
    for rel_file in ("README.md", "AGENTS.md", ".gitleaks.toml", ".gitignore"):
        shutil.copy2(REPO_ROOT / rel_file, dst / rel_file)
    return tmpdir, dst


def _read_yaml(path: pathlib.Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _write_yaml(path: pathlib.Path, data: dict) -> None:
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")


class TestProfileValidationR06(unittest.TestCase):
    """Negative regression tests for strict synthetic profile validation (R06)."""

    def setUp(self) -> None:
        self._tmpdir, self.tmp_root = _make_temp_repo_copy()

    def tearDown(self) -> None:
        self._tmpdir.cleanup()

    def _run(self) -> list[str]:
        _, errors = validate_repo.run_validation(repo_root=self.tmp_root, base_ref=None)
        return errors

    def test_pristine_copy_passes(self) -> None:
        self.assertEqual(self._run(), [])

    def test_rejects_web_access_enabled_in_synthetic_manual(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-manual/profile.yaml"
        data = _read_yaml(p)
        data["execution_and_network_policy"]["web_access"]["status"] = "allowed"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_POLICY_VIOLATION]" in e and "web_access" in e for e in errors), errors)

    def test_rejects_unrestricted_inference_in_synthetic_agentic(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        data["execution_and_network_policy"]["approved_model_inference_destinations"]["status"] = "allowed"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(
            any("[PROFILE_POLICY_VIOLATION]" in e and "approved_model_inference_destinations" in e for e in errors),
            errors,
        )

    def test_rejects_removal_of_mandatory_synthetic_manual_profile(self) -> None:
        shutil.rmtree(self.tmp_root / "profiles/examples/synthetic-manual")
        errors = self._run()
        self.assertTrue(
            any("[MISSING_MANDATORY_PROFILE]" in e and "synthetic-manual" in e for e in errors),
            errors,
        )

    def test_rejects_removal_of_mandatory_synthetic_agentic_profile(self) -> None:
        shutil.rmtree(self.tmp_root / "profiles/examples/synthetic-agentic")
        errors = self._run()
        self.assertTrue(
            any("[MISSING_MANDATORY_PROFILE]" in e and "synthetic-agentic" in e for e in errors),
            errors,
        )

    def test_rejects_profile_id_directory_mismatch(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-manual/profile.yaml"
        data = _read_yaml(p)
        data["profile_id"] = "wrong-profile-id"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_ID_MISMATCH]" in e for e in errors), errors)

    def test_rejects_non_synthetic_profile_kind(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        data["profile_kind"] = "enterprise"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_KIND_INVALID]" in e for e in errors), errors)

    def test_rejects_real_enterprise_data_permitted(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        data["data_constraints"]["real_enterprise_data_permitted"] = True
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_REAL_DATA_VIOLATION]" in e for e in errors), errors)

    def test_rejects_non_synthetic_allowed_data_class(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-manual/profile.yaml"
        data = _read_yaml(p)
        data["data_constraints"]["allowed_data_classes"].append("real_internal")
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_NON_SYNTHETIC_CLASS]" in e for e in errors), errors)

    def test_rejects_missing_policy_dimension(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-manual/profile.yaml"
        data = _read_yaml(p)
        del data["execution_and_network_policy"]["web_access"]
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_POLICY_INCOMPLETE]" in e for e in errors), errors)

    def test_rejects_invalid_capability_enumeration(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-manual/profile.yaml"
        data = _read_yaml(p)
        data["enterprise_capability_constraints"]["ai_and_cloud_services"][0]["status"] = "maybe"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_CAPABILITY_ENUM_INVALID]" in e for e in errors), errors)

    def test_rejects_missing_model_pinning_in_synthetic_agentic(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        data["execution_and_network_policy"]["approved_model_inference_destinations"]["allowed_hosts"][0]["model_id_pin_required"] = False
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_MODEL_PIN_MISSING]" in e for e in errors), errors)

    def test_rejects_wildcard_host_in_synthetic_agentic(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        data["execution_and_network_policy"]["approved_model_inference_destinations"]["allowed_hosts"][0]["host_id"] = "*"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_HOST_WILDCARD]" in e for e in errors), errors)

    def test_rejects_legacy_free_text_network_restriction_reproduced_case(self) -> None:
        """R06.1 reproduced negative test: free-text network_restriction must be rejected."""
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        host = data["execution_and_network_policy"]["approved_model_inference_destinations"]["allowed_hosts"][0]
        host["network_restriction"] = "Allow all outbound network traffic"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_HOST_UNEXPECTED_FIELDS]" in e for e in errors), errors)

    def test_rejects_permissive_host_network_mode_free_text_or_unknown(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        for bad_mode in ("Allow all outbound network traffic", "unrestricted", "allow_all", "offline", ""):
            data = _read_yaml(p)
            data["execution_and_network_policy"]["approved_model_inference_destinations"]["allowed_hosts"][0]["network_mode"] = bad_mode
            _write_yaml(p, data)
            errors = self._run()
            self.assertTrue(
                any("[PROFILE_HOST_NETWORK_MODE_INVALID]" in e for e in errors),
                f"Expected rejection for host network_mode={bad_mode!r}, got {errors}",
            )

    def test_rejects_non_offline_network_mode_in_synthetic_manual(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-manual/profile.yaml"
        for bad_mode in ("inference_only", "allow_all", "Allow all outbound network traffic"):
            data = _read_yaml(p)
            data["execution_and_network_policy"]["network_mode"] = bad_mode
            _write_yaml(p, data)
            errors = self._run()
            self.assertTrue(
                any("[PROFILE_NETWORK_MODE_INVALID]" in e for e in errors),
                f"Expected rejection for synthetic-manual network_mode={bad_mode!r}, got {errors}",
            )

    def test_rejects_inconsistent_network_mode_in_synthetic_agentic(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        data["execution_and_network_policy"]["network_mode"] = "offline"
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_NETWORK_MODE_INVALID]" in e for e in errors), errors)
        self.assertTrue(any("[PROFILE_CROSS_FIELD_CONFLICT]" in e for e in errors), errors)

    def test_rejects_missing_or_permissive_pinned_inference_destinations(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        for bad_dests in ([], ["*"], ["https://*.example.invalid"], ["any"], ["Allow all outbound network traffic"]):
            data = _read_yaml(p)
            data["execution_and_network_policy"]["approved_model_inference_destinations"]["allowed_hosts"][0]["pinned_inference_destinations"] = bad_dests
            _write_yaml(p, data)
            errors = self._run()
            self.assertTrue(
                any("[PROFILE_PINNED_DESTINATIONS_INVALID]" in e for e in errors),
                f"Expected rejection for pinned_inference_destinations={bad_dests!r}, got {errors}",
            )

    def test_informational_notes_are_not_parsed_normatively(self) -> None:
        """Human-readable notes stay informational when machine-readable policy enums are valid."""
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        data = _read_yaml(p)
        data["execution_and_network_policy"]["approved_model_inference_destinations"]["allowed_hosts"][0]["notes"] = (
            "Informational prose only: static config validation is separate from runtime enforcement."
        )
        _write_yaml(p, data)
        self.assertEqual(self._run(), [])

    def test_rejects_cross_field_conflict_forbidden_inference_with_destinations(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-manual/profile.yaml"
        data = _read_yaml(p)
        data["execution_and_network_policy"]["approved_model_inference_destinations"]["destinations"] = [
            "https://example.invalid/inference"
        ]
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PROFILE_CROSS_FIELD_CONFLICT]" in e for e in errors), errors)

    def test_rejects_incomplete_authorities_csv(self) -> None:
        auth_csv = self.tmp_root / "profiles/examples/synthetic-manual/authorities.csv"
        with auth_csv.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))
        with auth_csv.open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle).writerows(rows[:-1])
        errors = self._run()
        self.assertTrue(any("[PROFILE_ACTS_INCOMPLETE]" in e for e in errors), errors)


class TestKnowledgeIntegrityR07(unittest.TestCase):
    """Mutation-based negative tests for deterministic knowledge integrity (R07)."""

    def setUp(self) -> None:
        self._tmpdir, self.tmp_root = _make_temp_repo_copy()

    def tearDown(self) -> None:
        self._tmpdir.cleanup()

    def _run(self) -> list[str]:
        _, errors = validate_repo.run_validation(repo_root=self.tmp_root, base_ref=None)
        return errors

    def test_rejects_invalid_risk_ref_in_pattern_risk_matrix(self) -> None:
        p = self.tmp_root / "framework/catalogs/risks-and-mitigations/pattern-risk-matrix.yaml"
        data = _read_yaml(p)
        data["mappings"][0]["primary_risks"].append("R99")
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[MATRIX_UNKNOWN_RISK]" in e and "R99" in e for e in errors), errors)

    def test_rejects_duplicate_pattern_id(self) -> None:
        p = self.tmp_root / "framework/catalogs/architecture-patterns/deterministic-and-integration.yaml"
        data = _read_yaml(p)
        data["patterns"].append(copy.deepcopy(data["patterns"][0]))
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[DUPLICATE_PATTERN_ID]" in e for e in errors), errors)

    def test_rejects_invalid_risk_ref_in_pattern_catalog(self) -> None:
        p = self.tmp_root / "framework/catalogs/architecture-patterns/deterministic-and-integration.yaml"
        data = _read_yaml(p)
        data["patterns"][0]["risks_and_mitigations"]["primary_risks"].append("ZZ99")
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PATTERN_UNKNOWN_RISK]" in e and "ZZ99" in e for e in errors), errors)

    def test_rejects_primary_secondary_risk_overlap(self) -> None:
        p = self.tmp_root / "framework/catalogs/architecture-patterns/deterministic-and-integration.yaml"
        data = _read_yaml(p)
        overlap_risk = data["patterns"][0]["risks_and_mitigations"]["primary_risks"][0]
        data["patterns"][0]["risks_and_mitigations"]["secondary_risks"].append(overlap_risk)
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[PATTERN_RISK_OVERLAP]" in e for e in errors), errors)

    def test_rejects_bidirectional_mismatch_in_risks_yaml(self) -> None:
        p = self.tmp_root / "framework/catalogs/risks-and-mitigations/risks.yaml"
        data = _read_yaml(p)
        data["risks"][0]["related_patterns"].pop()
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[BIDIRECTIONAL_MISMATCH_PAT_ONLY]" in e for e in errors), errors)

    def test_rejects_matrix_catalog_primary_secondary_drift(self) -> None:
        p = self.tmp_root / "framework/catalogs/risks-and-mitigations/pattern-risk-matrix.yaml"
        data = _read_yaml(p)
        moved = data["mappings"][0]["primary_risks"].pop()
        data["mappings"][0]["secondary_risks"].append(moved)
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[MATRIX_CATALOG_PRIMARY_MISMATCH]" in e for e in errors), errors)

    def test_rejects_incomplete_architecture_index(self) -> None:
        p = self.tmp_root / "framework/catalogs/architecture-patterns/index.yaml"
        data = _read_yaml(p)
        data["routing_table"].pop()
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[ARCH_INDEX_INCOMPLETE]" in e for e in errors), errors)

    def test_rejects_unknown_authority_reference(self) -> None:
        p = self.tmp_root / "framework/catalogs/evaluation-criteria/criteria.yaml"
        data = _read_yaml(p)
        data["criteria"][0]["related_acts"].append("L99")
        _write_yaml(p, data)
        errors = self._run()
        self.assertTrue(any("[CRITERION_UNKNOWN_ACT]" in e and "L99" in e for e in errors), errors)

    def test_rejects_broken_manifest_file_reference(self) -> None:
        p = self.tmp_root / "framework/manifest.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data["catalogs"]["evaluation_criteria"]["path"] = "framework/catalogs/missing.yaml"
        p.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errors = self._run()
        self.assertTrue(any("[MANIFEST_BROKEN_REF]" in e for e in errors), errors)

    def test_rejects_provider_neutrality_violation(self) -> None:
        p = self.tmp_root / "framework/catalogs/architecture-patterns/generative-and-adaptation.yaml"
        text = p.read_text(encoding="utf-8") + "\n# accidental mention of Amazon Bedrock\n"
        p.write_text(text, encoding="utf-8")
        errors = self._run()
        self.assertTrue(any("[PROVIDER_NEUTRALITY_VIOLATION]" in e for e in errors), errors)

    def test_supports_extensible_catalog_growth_without_hardcoded_counts(self) -> None:
        """Adding a consistent P19 pattern must pass (proves zero hardcoded 18/36 limit)."""
        pat_file = self.tmp_root / "framework/catalogs/architecture-patterns/deterministic-and-integration.yaml"
        pat_data = _read_yaml(pat_file)
        p19 = copy.deepcopy(pat_data["patterns"][0])
        p19["id"] = "P19"
        p19["name"] = "Pattern synthétique d'extension"
        p19["risks_and_mitigations"]["primary_risks"] = ["R01"]
        p19["risks_and_mitigations"]["secondary_risks"] = []
        pat_data["patterns"].append(p19)
        _write_yaml(pat_file, pat_data)

        idx_file = self.tmp_root / "framework/catalogs/architecture-patterns/index.yaml"
        idx_data = _read_yaml(idx_file)
        idx_data["routing_table"].append(
            {
                "id": "P19",
                "name": "Pattern synthétique d'extension",
                "family": p19["family"],
                "trigger_question": "Test d'extensibilité ?",
                "baseline_comparator": "P01",
                "module": "deterministic-and-integration.yaml",
            }
        )
        _write_yaml(idx_file, idx_data)

        mat_file = self.tmp_root / "framework/catalogs/risks-and-mitigations/pattern-risk-matrix.yaml"
        mat_data = _read_yaml(mat_file)
        mat_data["mappings"].append(
            {
                "pattern_id": "P19",
                "pattern_name": "Pattern synthétique d'extension",
                "primary_risks": ["R01"],
                "secondary_risks": [],
                "starting_question": "Test d'extensibilité ?",
            }
        )
        _write_yaml(mat_file, mat_data)

        risk_file = self.tmp_root / "framework/catalogs/risks-and-mitigations/risks.yaml"
        risk_data = _read_yaml(risk_file)
        for r in risk_data["risks"]:
            if r["id"] == "R01":
                r["related_patterns"].append("P19")
        _write_yaml(risk_file, risk_data)

        mf_file = self.tmp_root / "framework/manifest.json"
        mf_data = json.loads(mf_file.read_text(encoding="utf-8"))
        mf_data["catalogs"]["architecture_patterns"]["item_count"] = len(idx_data["routing_table"])
        mf_file.write_text(json.dumps(mf_data, indent=2), encoding="utf-8")

        errors = self._run()
        self.assertEqual(errors, [])


class TestSemanticConsistencyR09ToR13(unittest.TestCase):
    """Mutation-based regression tests for REV-R09 through REV-R13."""

    def setUp(self) -> None:
        self._tmpdir, self.tmp_root = _make_temp_repo_copy()

    def tearDown(self) -> None:
        self._tmpdir.cleanup()

    def _run(self) -> list[str]:
        _, errors = validate_repo.run_validation(repo_root=self.tmp_root, base_ref=None)
        return errors

    # --- REV-R09: Architecture pattern consistency ---

    def test_rejects_unknown_pattern_id_in_skill(self) -> None:
        p = self.tmp_root / "framework/skills/frame-mandate/SKILL.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n- Reference invalide `P99`.\n", encoding="utf-8")
        errors = self._run()
        self.assertTrue(any("[UNKNOWN_PATTERN_REF]" in e and "P99" in e for e in errors), errors)

    def test_rejects_unknown_pattern_id_in_g08_template_csv(self) -> None:
        p = self.tmp_root / "framework/templates/G08_comparison.csv"
        p.write_text(p.read_text(encoding="utf-8").replace("P01 P02", "P01 P99"), encoding="utf-8")
        errors = self._run()
        self.assertTrue(any("[UNKNOWN_PATTERN_REF]" in e and "P99" in e for e in errors), errors)

    def test_rejects_mismatched_canonical_pattern_label_including_bold(self) -> None:
        p = self.tmp_root / "framework/skills/frame-mandate/references/discovery-questioning-guide.md"
        p.write_text(
            p.read_text(encoding="utf-8") + "\n- Mauvais libellé : **`P01`** (*Règles déterministes versionnées*).\n",
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[PATTERN_LABEL_MISMATCH]" in e for e in errors), errors)

    def test_rejects_semantic_swap_p01_p02_p03_p06(self) -> None:
        p = self.tmp_root / "framework/skills/frame-mandate/SKILL.md"
        p.write_text(
            p.read_text(encoding="utf-8")
            + "\n- Erreur REV-R09 : règles versionnées (P01), P02 workflow, P03: projection événementielle, P06: APIs existantes.\n",
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            sum("[PATTERN_SEMANTIC_CONFLICT]" in e for e in errors) >= 4,
            errors,
        )

    # --- REV-R10: Identifier collision namespaces (RSK- vs REV-) ---

    def test_rejects_unqualified_ambiguous_r02_identifier_in_template(self) -> None:
        p = self.tmp_root / "framework/templates/G01_framing.md"
        p.write_text(
            p.read_text(encoding="utf-8") + "\n- Référence ambiguë non qualifiée (R02).\n",
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[AMBIGUOUS_IDENTIFIER_UNQUALIFIED]" in e and "R02" in e for e in errors), errors)

    def test_rejects_unqualified_ambiguous_r01_identifier_in_profile(self) -> None:
        p = self.tmp_root / "profiles/examples/synthetic-agentic/profile.yaml"
        p.write_text(
            p.read_text(encoding="utf-8").replace("REV-R01", "R01"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[AMBIGUOUS_IDENTIFIER_UNQUALIFIED]" in e and "R01" in e for e in errors), errors)

    def test_accepts_explicit_rsk_and_rev_namespaces(self) -> None:
        p = self.tmp_root / "framework/templates/G01_framing.md"
        p.write_text(
            p.read_text(encoding="utf-8") + "\n- Références qualifiées : `RSK-R02` et `REV-R02`.\n",
            encoding="utf-8",
        )
        self.assertEqual(self._run(), [])

    # --- REV-R11: 6-dimension enterprise capability qualification ---

    def test_rejects_missing_capability_qualification_dimension_in_g01(self) -> None:
        p = self.tmp_root / "framework/templates/G01_framing.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace("mandate_availability", "legacy_status"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[MISSING_CAPABILITY_DIMENSION_R11]" in e and "mandate_availability" in e for e in errors),
            errors,
        )

    # --- REV-R12 / REV-R12.1: Evaluation isolation ---

    def test_rejects_claude_add_dir_in_demo_guide(self) -> None:
        p = self.tmp_root / "evals/human-protocols/frame-mandate-demo-guide.md"
        p.write_text(
            p.read_text(encoding="utf-8") + '\n```bash\nclaude --add-dir "$REPO_ROOT"\n```\n',
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[EVAL_ISOLATION_VIOLATION]" in e for e in errors), errors)

    def test_rejects_missing_runner_or_false_chmod_claim_in_demo_guide(self) -> None:
        p = self.tmp_root / "evals/human-protocols/frame-mandate-demo-guide.md"
        p.write_text(
            p.read_text(encoding="utf-8") + "\n- Garantie : seul `mandate/` est inscriptible.\n",
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[EVAL_ISOLATION_VIOLATION]" in e for e in errors), errors)

    def test_rejects_missing_strict_mode_in_isolated_runner(self) -> None:
        runner = self.tmp_root / "evals/human-protocols/run-isolated-frame-mandate-eval.sh"
        runner.write_text(
            runner.read_text(encoding="utf-8").replace("set -euo pipefail", "# removed"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[EVAL_ISOLATION_VIOLATION]" in e for e in errors), errors)

    def test_rejects_unsafe_eval_command_substitution_in_demo_guide(self) -> None:
        p = self.tmp_root / "evals/human-protocols/frame-mandate-demo-guide.md"
        p.write_text(
            p.read_text(encoding="utf-8") + '\n```bash\neval "$(./evals/human-protocols/run-isolated-frame-mandate-eval.sh prepare)"\n```\n',
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[EVAL_ISOLATION_VIOLATION]" in e and "eval" in e for e in errors), errors)

    def test_rejects_forbidden_avis_column_in_g08_template_csv(self) -> None:
        p = self.tmp_root / "framework/templates/G08_comparison.csv"
        lines = p.read_text(encoding="utf-8").splitlines()
        p.write_text(lines[0] + ",Avis\n" + lines[1] + ",Option retenue\n", encoding="utf-8")
        errors = self._run()
        self.assertTrue(any("[G08_NEUTRALITY_VIOLATION]" in e for e in errors), errors)

    # --- REV-R13: Adaptive questioning & direct synthesis ---

    def test_rejects_mandatory_three_decisive_questions_in_g01(self) -> None:
        p = self.tmp_root / "framework/templates/G01_framing.md"
        p.write_text(
            p.read_text(encoding="utf-8") + "\n### Les 3 questions décisives\n",
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[MANDATORY_THREE_QUESTIONS_R13]" in e for e in errors), errors)

    def test_rejects_removal_of_direct_synthesis_in_skill(self) -> None:
        p = self.tmp_root / "framework/skills/frame-mandate/SKILL.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace("directement à la synthèse", "toujours par 3 tours"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[MISSING_ADAPTIVE_QUESTIONING_R13]" in e for e in errors), errors)

    # --- REV-R14.1 / REV-R14.2: Shared adaptive interaction contract ---

    def test_rejects_broken_policy_manifest_reference(self) -> None:
        p = self.tmp_root / "framework/manifest.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data["policies"]["items"]["adaptive_interaction"] = "framework/policies/missing-policy.md"
        p.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errors = self._run()
        self.assertTrue(any("[MANIFEST_BROKEN_REF]" in e and "policies" in e for e in errors), errors)

    def test_rejects_missing_interaction_contract_attribute(self) -> None:
        p = self.tmp_root / "framework/policies/adaptive-interaction-policy.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace("`allow_delegation`", "`delegation_disabled`"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[MISSING_INTERACTION_CONTRACT_ATTR_R14]" in e and "allow_delegation" in e for e in errors),
            errors,
        )

    def test_rejects_missing_interaction_answer_type(self) -> None:
        p = self.tmp_root / "framework/policies/adaptive-interaction-policy.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace("`proposal_validation`", "`custom_approval`"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[MISSING_INTERACTION_ANSWER_TYPE_R14]" in e and "proposal_validation" in e for e in errors),
            errors,
        )

    def test_rejects_unqualified_r_identifier_in_shared_policy(self) -> None:
        p = self.tmp_root / "framework/policies/adaptive-interaction-policy.md"
        p.write_text(
            p.read_text(encoding="utf-8") + "\n- Référence ambiguë non qualifiée (R02).\n",
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[AMBIGUOUS_IDENTIFIER_UNQUALIFIED]" in e and "R02" in e for e in errors), errors)

    def test_rejects_runner_missing_policies_projection(self) -> None:
        runner = self.tmp_root / "evals/human-protocols/run-isolated-skill-eval.sh"
        runner.write_text(
            runner.read_text(encoding="utf-8").replace("adaptive-interaction-policy.md", "other.md"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(any("[EVAL_ISOLATION_POLICY_MISSING_R14]" in e for e in errors), errors)

    def test_rejects_non_projection_safe_relative_policy_link_in_skill_r14_3(self) -> None:
        """REV-R14.3: ../../policies/... works in repo layout but breaks under .claude/skills/frame-mandate/."""
        skill_md = self.tmp_root / "framework/skills/frame-mandate/SKILL.md"
        skill_md.write_text(
            skill_md.read_text(encoding="utf-8").replace(
                "../../../framework/policies/adaptive-interaction-policy.md",
                "../../policies/adaptive-interaction-policy.md",
            ),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[BROKEN_PROJECTED_SKILL_LINK_R14_3]" in e and "SKILL.md" in e for e in errors),
            errors,
        )

    def test_rejects_non_projection_safe_relative_policy_link_in_nested_reference_r14_3(self) -> None:
        """REV-R14.3: ../../../policies/... breaks under .claude/skills/frame-mandate/references/."""
        ref_md = self.tmp_root / "framework/skills/frame-mandate/references/discovery-questioning-guide.md"
        ref_md.write_text(
            ref_md.read_text(encoding="utf-8").replace(
                "../../../../framework/policies/adaptive-interaction-policy.md",
                "../../../policies/adaptive-interaction-policy.md",
            ),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[BROKEN_PROJECTED_SKILL_LINK_R14_3]" in e and "discovery-questioning-guide.md" in e for e in errors),
            errors,
        )

    # --- REV-R15..REV-R18: Expert discovery policy & projected reference checks ---

    def test_rejects_missing_priority_class_in_expert_discovery_policy_r16(self) -> None:
        p = self.tmp_root / "framework/policies/expert-discovery-policy.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace("`High decision value`", "`Priority B`"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[MISSING_PRIORITY_CLASS_R16]" in e and "High decision value" in e for e in errors),
            errors,
        )

    def test_rejects_missing_stakeholder_preference_in_expert_discovery_policy_r18(self) -> None:
        p = self.tmp_root / "framework/policies/expert-discovery-policy.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace("`Collaborative`", "`DefaultMode`"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[MISSING_STAKEHOLDER_PREFERENCE_R18]" in e and "Collaborative" in e for e in errors),
            errors,
        )

    def test_rejects_missing_completion_state_in_expert_discovery_policy_r15(self) -> None:
        p = self.tmp_root / "framework/policies/expert-discovery-policy.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace("`Blocked pending authorization`", "`WaitingAuth`"),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any("[MISSING_COMPLETION_STATE_R15]" in e and "Blocked pending authorization" in e for e in errors),
            errors,
        )

    def test_rejects_broken_projected_link_in_expert_prioritization_reference(self) -> None:
        ref_md = self.tmp_root / "framework/skills/frame-mandate/references/expert-prioritization-and-option-generation.md"
        ref_md.write_text(
            ref_md.read_text(encoding="utf-8").replace(
                "../../../../framework/policies/expert-discovery-policy.md",
                "../../../policies/expert-discovery-policy.md",
            ),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any(
                "[BROKEN_PROJECTED_SKILL_LINK_R14_3]" in e
                and "expert-prioritization-and-option-generation.md" in e
                for e in errors
            ),
            errors,
        )

    def test_rejects_broken_projected_link_in_compare_options_skill_r14_3(self) -> None:
        skill_md = self.tmp_root / "framework/skills/compare-options/SKILL.md"
        skill_md.write_text(
            skill_md.read_text(encoding="utf-8").replace(
                "../../../framework/policies/adaptive-interaction-policy.md",
                "../../policies/adaptive-interaction-policy.md",
            ),
            encoding="utf-8",
        )
        errors = self._run()
        self.assertTrue(
            any(
                "[BROKEN_PROJECTED_SKILL_LINK_R14_3]" in e
                and "compare-options/SKILL.md" in e
                for e in errors
            ),
            errors,
        )


if __name__ == "__main__":
    unittest.main()
