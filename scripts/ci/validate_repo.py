#!/usr/bin/env python3
"""Static repository hygiene & knowledge integrity validator (Mission 002A).

IMPORTANT SECURITY BOUNDARY (R06):
This script performs STATIC CONFIGURATION AND KNOWLEDGE INTEGRITY VALIDATION
(CI hygiene) ONLY. It verifies that declared policies, synthetic profiles,
catalogs, links, and manifests are internally consistent and structurally sound.
It does NOT enforce runtime security controls (OS sandboxing, network egress
blocking, IAM, or DLP — Layers C3/C4/C5), and it is NOT the MVP-0B
deterministic domain validation kernel (`src/architect_kernel/`).

Agent Skills validation (`skills-ref`) is intentionally decoupled into
`scripts/ci/validate_skills.py` (R05) so the `static-hygiene` CI job requires
only Python 3.12 + PyYAML.
"""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import subprocess
import sys
from typing import Any

import yaml

DEFAULT_REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
CONCEPTION_REF_RE = re.compile(
    r"`((?:docs/design/conception/)?([0-9][0-9A-Za-z_]*/[A-Za-z0-9_./-]+\.(?:md|csv|txt|zip)))`"
)

REQUIRED_PATTERN_FIELDS = [
    "id",
    "name",
    "family",
    "description",
    "business_problem",
    "applicability",
    "contraindications",
    "prerequisites",
    "existing_enterprise_capabilities",
    "architecture_trade_offs",
    "security_considerations",
    "information_classification_constraints",
    "risks_and_mitigations",
    "operational_considerations",
    "cost_drivers",
    "evaluation_criteria",
    "alternatives",
    "reversibility",
    "references",
    "review_date",
]

PLACEHOLDER_VALUES = {"tbd", "todo", "placeholder", "n/a", "xxx", "..."}

MANDATORY_SYNTHETIC_PROFILES = ("synthetic-manual", "synthetic-agentic")

ALLOWED_CAPABILITY_STATUSES = {
    "mandatory",
    "approved",
    "preferred",
    "unknown",
    "forbidden",
}

REQUIRED_POLICY_AXES = {
    "local_deterministic_execution",
    "approved_model_inference_destinations",
    "enterprise_system_connectivity",
    "web_access",
    "arbitrary_external_tool_execution",
}

REQUIRED_POLICY_KEYS = {"network_mode"} | REQUIRED_POLICY_AXES

ALLOWED_NETWORK_MODES = {"offline", "inference_only"}

EXPECTED_NETWORK_MODE_BY_PROFILE = {
    "synthetic-manual": "offline",
    "synthetic-agentic": "inference_only",
}

ALLOWED_HOST_KEYS = {
    "host_id",
    "version_pin_required",
    "model_id_pin_required",
    "network_mode",
    "pinned_inference_destinations",
    "notes",
}

REQUIRED_HOST_KEYS = {
    "host_id",
    "version_pin_required",
    "model_id_pin_required",
    "network_mode",
    "pinned_inference_destinations",
}

FORBIDDEN_DESTINATION_TOKENS = {
    "*",
    "any",
    "all",
    "unrestricted",
    "allow_all",
    "outbound",
    "default",
}

ALLOWED_POLICY_STATUS_BY_PROFILE = {
    "synthetic-manual": {
        "local_deterministic_execution": {"allowed"},
        "approved_model_inference_destinations": {"forbidden"},
        "enterprise_system_connectivity": {"forbidden"},
        "web_access": {"forbidden"},
        "arbitrary_external_tool_execution": {"forbidden"},
    },
    "synthetic-agentic": {
        "local_deterministic_execution": {"allowed"},
        "approved_model_inference_destinations": {"allowed_pinned_only"},
        "enterprise_system_connectivity": {"forbidden"},
        "web_access": {"forbidden"},
        "arbitrary_external_tool_execution": {"forbidden"},
    },
}

EXPECTED_ENV_SCOPE_BY_PROFILE = {
    "synthetic-manual": "local_offline_deterministic",
    "synthetic-agentic": "local_synthetic_with_pinned_agent_host",
}

REQUIRED_FORBIDDEN_DATA_CLASSES = {
    "real_customer_data",
    "real_enterprise_confidential",
    "credentials_or_secrets",
}

REQUIRED_AGENTIC_REPORTING_FIELDS = {
    "profile_id",
    "host_name",
    "host_version",
    "model_id",
    "execution_timestamp_iso8601_tz",
    "framework_method_version",
}

AWS_PROVIDER_TERMS_RE = re.compile(
    r"\b("
    r"amazon\s+bedrock|bedrock|agentcore|opensearch|cloudwatch|privatelink|"
    r"well-architected|step\s+functions|sagemaker|dynamodb|aws\s+kms|cloudtrail"
    r")\b",
    re.IGNORECASE,
)


def _load_yaml(path: pathlib.Path, repo_root: pathlib.Path, errors: list[str]) -> Any:
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if data is None:
            errors.append(f"[EMPTY_YAML] {path.relative_to(repo_root)}")
        return data
    except Exception as exc:  # noqa: BLE001
        errors.append(f"[INVALID_YAML] {path.relative_to(repo_root)}: {exc}")
        return None


def _load_json(path: pathlib.Path, repo_root: pathlib.Path, errors: list[str]) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"[INVALID_JSON] {path.relative_to(repo_root)}: {exc}")
        return None


def collect_markdown_files(repo_root: pathlib.Path) -> list[pathlib.Path]:
    scan_dirs = [
        repo_root / "docs" / "architecture",
        repo_root / "framework",
        repo_root / "providers",
        repo_root / "profiles",
    ]
    scan_files = [
        repo_root / "README.md",
        repo_root / "AGENTS.md",
    ]
    files: list[pathlib.Path] = [p for p in scan_files if p.is_file()]
    for directory in scan_dirs:
        if directory.is_dir():
            files.extend(sorted(directory.rglob("*.md")))
    return sorted(set(files))


def validate_markdown_links_and_refs(
    repo_root: pathlib.Path, errors: list[str]
) -> tuple[int, int, int]:
    conception_dir = repo_root / "docs" / "design" / "conception"
    conception_files = (
        {
            str(p.relative_to(conception_dir))
            for p in conception_dir.rglob("*")
            if p.is_file()
        }
        if conception_dir.is_dir()
        else set()
    )
    md_files = collect_markdown_files(repo_root)
    links_checked = 0
    refs_checked = 0

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

        for match in LINK_RE.finditer(stripped):
            target = match.group(1).strip()
            if (
                target.startswith("http://")
                or target.startswith("https://")
                or target.startswith("mailto:")
                or target.startswith("#")
            ):
                continue
            links_checked += 1
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"[BROKEN_LINK] {md_file.relative_to(repo_root)} -> {target}"
                )

        for match in CONCEPTION_REF_RE.finditer(stripped):
            rel_ref = match.group(2)
            refs_checked += 1
            if conception_files and rel_ref not in conception_files:
                errors.append(
                    f"[MISSING_DESIGN_REF] {md_file.relative_to(repo_root)} -> {rel_ref}"
                )

    return len(md_files), links_checked, refs_checked


def validate_structured_syntax(
    repo_root: pathlib.Path, errors: list[str]
) -> dict[str, int]:
    counts = {"json": 0, "yaml": 0, "csv": 0}
    structured_dirs = [
        repo_root / "framework",
        repo_root / "providers",
        repo_root / "profiles",
    ]
    for base in structured_dirs:
        if not base.is_dir():
            continue

        for path in sorted(base.rglob("*.json")):
            counts["json"] += 1
            _load_json(path, repo_root, errors)

        for path in sorted(list(base.rglob("*.yaml")) + list(base.rglob("*.yml"))):
            counts["yaml"] += 1
            _load_yaml(path, repo_root, errors)

        for path in sorted(base.rglob("*.csv")):
            counts["csv"] += 1
            raw = path.read_bytes()
            if raw.startswith(b"\xef\xbb\xbf"):
                errors.append(
                    f"[CSV_UTF8_BOM] {path.relative_to(repo_root)} must be UTF-8 without BOM"
                )
            try:
                with path.open("r", encoding="utf-8", newline="") as handle:
                    rows = list(csv.reader(handle))
                if len(rows) < 2:
                    errors.append(
                        f"[CSV_TOO_SHORT] {path.relative_to(repo_root)} must contain header and data"
                    )
                else:
                    width = len(rows[0])
                    for idx, row in enumerate(rows[1:], start=2):
                        if len(row) != width:
                            errors.append(
                                f"[CSV_COLUMN_MISMATCH] {path.relative_to(repo_root)}:{idx} "
                                f"expected {width} cols, found {len(row)}"
                            )
            except Exception as exc:  # noqa: BLE001
                errors.append(f"[INVALID_CSV] {path.relative_to(repo_root)}: {exc}")

    return counts


def validate_profiles_r06(
    repo_root: pathlib.Path,
    valid_act_ids: set[str],
    errors: list[str],
) -> int:
    """Strict static configuration validation for mandatory synthetic profiles (R06)."""
    profiles_dir = repo_root / "profiles" / "examples"
    if not profiles_dir.is_dir():
        errors.append("[MISSING_PROFILES_DIR] profiles/examples/ directory not found")
        return 0

    for mandatory_name in MANDATORY_SYNTHETIC_PROFILES:
        mandatory_path = profiles_dir / mandatory_name / "profile.yaml"
        if not mandatory_path.is_file():
            errors.append(
                f"[MISSING_MANDATORY_PROFILE] Required synthetic profile missing: "
                f"profiles/examples/{mandatory_name}/profile.yaml"
            )

    profile_dirs = sorted(
        d for d in profiles_dir.iterdir() if d.is_dir() and not d.name.startswith(".")
    )
    checked = 0

    for pdir in profile_dirs:
        pfile = pdir / "profile.yaml"
        if not pfile.is_file():
            errors.append(
                f"[PROFILE_MISSING_FILE] Directory profiles/examples/{pdir.name}/ lacks profile.yaml"
            )
            continue

        checked += 1
        rel = pfile.relative_to(repo_root)
        data = _load_yaml(pfile, repo_root, errors)
        if not isinstance(data, dict):
            errors.append(f"[PROFILE_INVALID_ROOT] {rel} must be a YAML mapping")
            continue

        # 1. Identity & directory consistency
        profile_id = data.get("profile_id")
        if profile_id != pdir.name:
            errors.append(
                f"[PROFILE_ID_MISMATCH] {rel}: profile_id={profile_id!r} "
                f"must match directory name {pdir.name!r}"
            )
        if data.get("profile_kind") != "synthetic":
            errors.append(
                f"[PROFILE_KIND_INVALID] {rel}: profile_kind must be 'synthetic', "
                f"found {data.get('profile_kind')!r}"
            )
        expected_scope = EXPECTED_ENV_SCOPE_BY_PROFILE.get(pdir.name)
        if expected_scope and data.get("environment_scope") != expected_scope:
            errors.append(
                f"[PROFILE_ENV_SCOPE_INVALID] {rel}: environment_scope must be "
                f"{expected_scope!r}, found {data.get('environment_scope')!r}"
            )

        # 2. Synthetic-only data constraints
        dc = data.get("data_constraints")
        if not isinstance(dc, dict):
            errors.append(f"[PROFILE_DATA_CONSTRAINTS_MISSING] {rel}")
        else:
            if dc.get("real_enterprise_data_permitted") is not False:
                errors.append(
                    f"[PROFILE_REAL_DATA_VIOLATION] {rel}: "
                    "real_enterprise_data_permitted must be strictly false"
                )
            allowed_classes = dc.get("allowed_data_classes")
            if not isinstance(allowed_classes, list) or not allowed_classes:
                errors.append(
                    f"[PROFILE_ALLOWED_CLASSES_INVALID] {rel}: must be a non-empty list"
                )
            else:
                for cls_name in allowed_classes:
                    if not isinstance(cls_name, str) or not cls_name.startswith("synthetic_"):
                        errors.append(
                            f"[PROFILE_NON_SYNTHETIC_CLASS] {rel}: "
                            f"allowed_data_classes entry {cls_name!r} must start with 'synthetic_'"
                        )
            forbidden_classes = set(dc.get("forbidden_data_classes") or [])
            missing_forbidden = REQUIRED_FORBIDDEN_DATA_CLASSES - forbidden_classes
            if missing_forbidden:
                errors.append(
                    f"[PROFILE_FORBIDDEN_CLASSES_INCOMPLETE] {rel}: "
                    f"missing {sorted(missing_forbidden)}"
                )

        # 3. Information classification levels must forbid external transfer
        icp = data.get("information_classification_policy")
        if not isinstance(icp, dict) or not isinstance(icp.get("levels"), list) or not icp["levels"]:
            errors.append(f"[PROFILE_CLASSIFICATION_MISSING] {rel}")
        else:
            for lvl in icp["levels"]:
                if not isinstance(lvl, dict) or lvl.get("external_transfer_allowed") is not False:
                    errors.append(
                        f"[PROFILE_EXTERNAL_TRANSFER_VIOLATION] {rel}: "
                        f"classification level {lvl!r} must have external_transfer_allowed: false"
                    )

        # 4. Machine-readable network_mode + five execution & network policy dimensions + cross-field checks
        policy = data.get("execution_and_network_policy")
        if not isinstance(policy, dict):
            errors.append(f"[PROFILE_POLICY_MISSING] {rel}")
        else:
            policy_keys = set(policy.keys())
            missing_keys = REQUIRED_POLICY_KEYS - policy_keys
            extra_keys = policy_keys - REQUIRED_POLICY_KEYS
            if missing_keys:
                errors.append(
                    f"[PROFILE_POLICY_INCOMPLETE] {rel}: missing keys {sorted(missing_keys)}"
                )
            if extra_keys:
                errors.append(
                    f"[PROFILE_POLICY_UNKNOWN_AXES] {rel}: unexpected keys {sorted(extra_keys)}"
                )

            network_mode = policy.get("network_mode")
            expected_mode = EXPECTED_NETWORK_MODE_BY_PROFILE.get(pdir.name)
            if network_mode not in ALLOWED_NETWORK_MODES or (
                expected_mode and network_mode != expected_mode
            ):
                errors.append(
                    f"[PROFILE_NETWORK_MODE_INVALID] {rel}: network_mode={network_mode!r} "
                    f"must be {expected_mode!r} (allowed enum: {sorted(ALLOWED_NETWORK_MODES)})"
                )

            allowed_map = ALLOWED_POLICY_STATUS_BY_PROFILE.get(pdir.name)
            for axis in sorted(REQUIRED_POLICY_AXES & policy_keys):
                entry = policy.get(axis)
                if not isinstance(entry, dict):
                    errors.append(f"[PROFILE_POLICY_AXIS_INVALID] {rel}: {axis} must be a mapping")
                    continue
                status = entry.get("status")
                scope = entry.get("scope")
                if not isinstance(scope, str) or not scope.strip():
                    errors.append(f"[PROFILE_POLICY_SCOPE_MISSING] {rel}: {axis}.scope is empty")
                if allowed_map and status not in allowed_map[axis]:
                    errors.append(
                        f"[PROFILE_POLICY_VIOLATION] {rel}: {axis}.status={status!r} "
                        f"not in allowed {sorted(allowed_map[axis])} for {pdir.name}"
                    )

            # Cross-field inference & machine-readable host policy checks (R06.1)
            inf = policy.get("approved_model_inference_destinations")
            if isinstance(inf, dict):
                inf_status = inf.get("status")
                if network_mode == "offline" and inf_status != "forbidden":
                    errors.append(
                        f"[PROFILE_CROSS_FIELD_CONFLICT] {rel}: network_mode='offline' "
                        f"requires approved_model_inference_destinations.status='forbidden', found {inf_status!r}"
                    )
                if network_mode == "inference_only" and inf_status != "allowed_pinned_only":
                    errors.append(
                        f"[PROFILE_CROSS_FIELD_CONFLICT] {rel}: network_mode='inference_only' "
                        f"requires approved_model_inference_destinations.status='allowed_pinned_only', found {inf_status!r}"
                    )

                if inf_status == "forbidden":
                    if inf.get("destinations"):
                        errors.append(
                            f"[PROFILE_CROSS_FIELD_CONFLICT] {rel}: forbidden inference "
                            "cannot declare non-empty destinations"
                        )
                    if inf.get("allowed_hosts"):
                        errors.append(
                            f"[PROFILE_CROSS_FIELD_CONFLICT] {rel}: forbidden inference "
                            "cannot declare allowed_hosts"
                        )
                elif inf_status == "allowed_pinned_only":
                    if inf.get("destinations"):
                        errors.append(
                            f"[PROFILE_UNRESTRICTED_DESTINATIONS] {rel}: allowed_pinned_only "
                            "must use pinned allowed_hosts, not raw destinations"
                        )
                    hosts = inf.get("allowed_hosts")
                    if not isinstance(hosts, list) or not hosts:
                        errors.append(
                            f"[PROFILE_PINNING_MISSING] {rel}: allowed_pinned_only requires "
                            "non-empty allowed_hosts"
                        )
                    else:
                        for host in hosts:
                            if not isinstance(host, dict):
                                errors.append(f"[PROFILE_HOST_INVALID] {rel}: host entry must be mapping")
                                continue
                            host_keys = set(host.keys())
                            unexpected_host_keys = host_keys - ALLOWED_HOST_KEYS
                            if unexpected_host_keys:
                                errors.append(
                                    f"[PROFILE_HOST_UNEXPECTED_FIELDS] {rel}: host {host.get('host_id')!r} "
                                    f"contains disallowed field(s) {sorted(unexpected_host_keys)} "
                                    "(use machine-readable network_mode + pinned_inference_destinations; "
                                    "informational text belongs in notes)"
                                )
                            missing_host_keys = REQUIRED_HOST_KEYS - host_keys
                            if missing_host_keys:
                                errors.append(
                                    f"[PROFILE_HOST_FIELDS_MISSING] {rel}: host {host.get('host_id')!r} "
                                    f"missing required field(s) {sorted(missing_host_keys)}"
                                )
                            hid = host.get("host_id")
                            if not isinstance(hid, str) or not hid.strip() or "*" in hid or hid.lower() in {"any", "all"}:
                                errors.append(
                                    f"[PROFILE_HOST_WILDCARD] {rel}: invalid or wildcard host_id {hid!r}"
                                )
                            if host.get("version_pin_required") is not True:
                                errors.append(
                                    f"[PROFILE_VERSION_PIN_MISSING] {rel}: host {hid!r} "
                                    "must set version_pin_required: true"
                                )
                            if host.get("model_id_pin_required") is not True:
                                errors.append(
                                    f"[PROFILE_MODEL_PIN_MISSING] {rel}: host {hid!r} "
                                    "must set model_id_pin_required: true"
                                )
                            host_mode = host.get("network_mode")
                            if host_mode != "inference_only":
                                errors.append(
                                    f"[PROFILE_HOST_NETWORK_MODE_INVALID] {rel}: host {hid!r} "
                                    f"must set network_mode='inference_only', found {host_mode!r}"
                                )
                            pinned_dests = host.get("pinned_inference_destinations")
                            if not isinstance(pinned_dests, list) or not pinned_dests:
                                errors.append(
                                    f"[PROFILE_PINNED_DESTINATIONS_INVALID] {rel}: host {hid!r} "
                                    "must declare a non-empty pinned_inference_destinations list"
                                )
                            else:
                                seen_dests: set[str] = set()
                                for dest in pinned_dests:
                                    if (
                                        not isinstance(dest, str)
                                        or not dest.strip()
                                        or "*" in dest
                                        or any(c.isspace() for c in dest)
                                        or dest.strip().lower() in FORBIDDEN_DESTINATION_TOKENS
                                    ):
                                        errors.append(
                                            f"[PROFILE_PINNED_DESTINATIONS_INVALID] {rel}: host {hid!r} "
                                            f"has invalid or permissive destination {dest!r}"
                                        )
                                    elif dest in seen_dests:
                                        errors.append(
                                            f"[PROFILE_PINNED_DESTINATIONS_DUPLICATE] {rel}: host {hid!r} "
                                            f"duplicates destination {dest!r}"
                                        )
                                    seen_dests.add(dest)
                            if "notes" in host and not isinstance(host["notes"], str):
                                errors.append(
                                    f"[PROFILE_HOST_NOTES_INVALID] {rel}: host {hid!r} notes must be a string"
                                )

        # 5. Agentic evaluation reporting requirements
        if pdir.name == "synthetic-agentic":
            rep = data.get("evaluation_reporting_requirements")
            if not isinstance(rep, dict):
                errors.append(f"[PROFILE_REPORTING_MISSING] {rel}")
            else:
                if rep.get("never_mix_with_deterministic_ci") is not True:
                    errors.append(
                        f"[PROFILE_REPORTING_CI_MIX] {rel}: "
                        "never_mix_with_deterministic_ci must be true"
                    )
                must_rec = set(rep.get("must_record") or [])
                missing_rep = REQUIRED_AGENTIC_REPORTING_FIELDS - must_rec
                if missing_rep:
                    errors.append(
                        f"[PROFILE_REPORTING_FIELDS_MISSING] {rel}: missing {sorted(missing_rep)}"
                    )

        # 6. Enterprise capability constraints enum check
        ecc = data.get("enterprise_capability_constraints")
        if not isinstance(ecc, dict) or not ecc:
            errors.append(f"[PROFILE_CAPABILITIES_MISSING] {rel}")
        else:
            for group_name, items in ecc.items():
                if not isinstance(items, list):
                    errors.append(
                        f"[PROFILE_CAPABILITY_GROUP_INVALID] {rel}: {group_name} must be a list"
                    )
                    continue
                for item in items:
                    if not isinstance(item, dict) or item.get("status") not in ALLOWED_CAPABILITY_STATUSES:
                        errors.append(
                            f"[PROFILE_CAPABILITY_ENUM_INVALID] {rel}: invalid status "
                            f"{item.get('status') if isinstance(item, dict) else item!r} in {group_name}"
                        )

        # 7. Authorities registry file & cross-reference with decision-rights.yaml
        bounds = (
            data.get("enforcement_boundaries")
            or data.get("enforcement_boundaries_and_residual_risks")
            or {}
        )
        auth_rel = bounds.get("authorities_registry")
        if not isinstance(auth_rel, str) or not auth_rel.strip():
            errors.append(f"[PROFILE_AUTHORITIES_MISSING] {rel}: authorities_registry not set")
        else:
            auth_path = pdir / auth_rel
            if not auth_path.is_file():
                errors.append(
                    f"[PROFILE_AUTHORITIES_NOT_FOUND] {rel}: {auth_rel} does not exist"
                )
            else:
                with auth_path.open("r", encoding="utf-8", newline="") as handle:
                    rows = list(csv.DictReader(handle))
                seen_acts: set[str] = set()
                for idx, row in enumerate(rows, start=2):
                    act_id = (row.get("act_id") or "").strip()
                    if act_id in seen_acts:
                        errors.append(
                            f"[PROFILE_DUPLICATE_ACT] {auth_path.relative_to(repo_root)}:{idx} duplicate {act_id}"
                        )
                    seen_acts.add(act_id)
                    if row.get("delegation_status") != "synthetic_exercise_only":
                        errors.append(
                            f"[PROFILE_NON_SYNTHETIC_DELEGATION] {auth_path.relative_to(repo_root)}:{idx} "
                            f"delegation_status must be 'synthetic_exercise_only'"
                        )
                    if row.get("requires_explicit_human_act") != "true":
                        errors.append(
                            f"[PROFILE_HUMAN_ACT_REQUIRED] {auth_path.relative_to(repo_root)}:{idx} "
                            "requires_explicit_human_act must be 'true'"
                        )
                    for role_col in ("synthetic_responsible_role", "synthetic_accountable_authority"):
                        val = (row.get(role_col) or "").strip()
                        if not val.startswith("synthetic-"):
                            errors.append(
                                f"[PROFILE_NON_SYNTHETIC_ROLE] {auth_path.relative_to(repo_root)}:{idx} "
                                f"{role_col}={val!r} must start with 'synthetic-'"
                            )
                if valid_act_ids:
                    missing_acts = valid_act_ids - seen_acts
                    unknown_acts = seen_acts - valid_act_ids
                    if missing_acts:
                        errors.append(
                            f"[PROFILE_ACTS_INCOMPLETE] {auth_path.relative_to(repo_root)}: "
                            f"missing acts {sorted(missing_acts)}"
                        )
                    if unknown_acts:
                        errors.append(
                            f"[PROFILE_ACTS_UNKNOWN] {auth_path.relative_to(repo_root)}: "
                            f"unknown acts {sorted(unknown_acts)}"
                        )

    return checked


def _check_unique_ids(
    items: list[dict[str, Any]],
    id_key: str,
    context: str,
    errors: list[str],
) -> list[str]:
    ids: list[str] = []
    seen: set[str] = set()
    for item in items:
        val = item.get(id_key)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"[MISSING_ID] {context}: missing or empty {id_key}")
            continue
        if val in seen:
            errors.append(f"[DUPLICATE_ID] {context}: duplicate {id_key}={val!r}")
        seen.add(val)
        ids.append(val)
    return ids


def validate_knowledge_integrity_r07(
    repo_root: pathlib.Path,
    errors: list[str],
) -> tuple[dict[str, int], set[str]]:
    """Deterministic, count-agnostic knowledge integrity validation (R07)."""
    metrics = {
        "patterns": 0,
        "risks": 0,
        "criteria": 0,
        "authorities": 0,
        "enterprise_principles": 0,
        "pattern_risk_links": 0,
        "aws_controls": 0,
    }

    # --- 1. Manifest-to-file references ---
    fw_manifest_path = repo_root / "framework" / "manifest.json"
    if not fw_manifest_path.is_file():
        errors.append("[MISSING_MANIFEST] framework/manifest.json not found")
        return metrics, set()

    fw_manifest = _load_json(fw_manifest_path, repo_root, errors)
    if not isinstance(fw_manifest, dict):
        return metrics, set()

    if fw_manifest.get("provider_neutral") is not True:
        errors.append("[PROVIDER_NEUTRALITY] framework/manifest.json must declare provider_neutral: true")

    entry = fw_manifest.get("progressive_disclosure_entrypoint")
    if not isinstance(entry, str) or not (repo_root / entry).is_file():
        errors.append(f"[MANIFEST_BROKEN_REF] framework/manifest.json -> {entry!r}")

    catalogs_meta = fw_manifest.get("catalogs") or {}
    for cat_key, cat_def in catalogs_meta.items():
        if not isinstance(cat_def, dict):
            errors.append(f"[MANIFEST_INVALID_CATALOG] framework/manifest.json: {cat_key}")
            continue
        for single_key in ("path", "index"):
            if single_key in cat_def:
                rel_p = cat_def[single_key]
                if not isinstance(rel_p, str) or not (repo_root / rel_p).is_file():
                    errors.append(
                        f"[MANIFEST_BROKEN_REF] framework/manifest.json catalogs.{cat_key}.{single_key} -> {rel_p!r}"
                    )
        for mod_p in cat_def.get("modules") or []:
            if not isinstance(mod_p, str) or not (repo_root / mod_p).is_file():
                errors.append(
                    f"[MANIFEST_BROKEN_REF] framework/manifest.json catalogs.{cat_key}.modules -> {mod_p!r}"
                )

    templates_meta = fw_manifest.get("templates")
    if isinstance(templates_meta, dict):
        readme_p = templates_meta.get("readme")
        if readme_p is not None and (not isinstance(readme_p, str) or not (repo_root / readme_p).is_file()):
            errors.append(f"[MANIFEST_BROKEN_REF] framework/manifest.json templates.readme -> {readme_p!r}")
        for tpl_id, tpl_p in (templates_meta.get("items") or {}).items():
            if not isinstance(tpl_p, str) or not (repo_root / tpl_p).is_file():
                errors.append(
                    f"[MANIFEST_BROKEN_REF] framework/manifest.json templates.items.{tpl_id} -> {tpl_p!r}"
                )

    policies_meta = fw_manifest.get("policies")
    if isinstance(policies_meta, dict):
        pol_readme = policies_meta.get("readme")
        if pol_readme is not None and (not isinstance(pol_readme, str) or not (repo_root / pol_readme).is_file()):
            errors.append(f"[MANIFEST_BROKEN_REF] framework/manifest.json policies.readme -> {pol_readme!r}")
        for pol_id, pol_p in (policies_meta.get("items") or {}).items():
            if not isinstance(pol_p, str) or not (repo_root / pol_p).is_file():
                errors.append(
                    f"[MANIFEST_BROKEN_REF] framework/manifest.json policies.items.{pol_id} -> {pol_p!r}"
                )

    skills_meta = fw_manifest.get("skills")
    if isinstance(skills_meta, dict):
        for sk in skills_meta.get("items") or []:
            if not isinstance(sk, dict):
                continue
            sk_name = sk.get("name")
            sk_path = sk.get("path")
            if not isinstance(sk_path, str) or not (repo_root / sk_path).is_file():
                errors.append(
                    f"[MANIFEST_BROKEN_REF] framework/manifest.json skills.{sk_name}.path -> {sk_path!r}"
                )
            for list_key in ("references", "assets"):
                for ref_p in sk.get(list_key) or []:
                    if not isinstance(ref_p, str) or not (repo_root / ref_p).is_file():
                        errors.append(
                            f"[MANIFEST_BROKEN_REF] framework/manifest.json skills.{sk_name}.{list_key} -> {ref_p!r}"
                        )

    for pack in fw_manifest.get("optional_provider_packs") or []:
        if pack.get("loaded_by_default") is not False:
            errors.append(
                f"[PROVIDER_DEFAULT_LOAD_VIOLATION] optional provider pack {pack.get('provider_id')!r} "
                "must set loaded_by_default: false"
            )
        pm_path = pack.get("manifest_path")
        if not isinstance(pm_path, str) or not (repo_root / pm_path).is_file():
            errors.append(f"[MANIFEST_BROKEN_REF] optional_provider_packs -> {pm_path!r}")
        else:
            p_manifest = _load_json(repo_root / pm_path, repo_root, errors)
            if isinstance(p_manifest, dict):
                if p_manifest.get("optional") is not True or p_manifest.get("loaded_by_default") is not False:
                    errors.append(
                        f"[PROVIDER_PACK_POLICY] {pm_path} must declare optional: true and loaded_by_default: false"
                    )
                for m_key, m_rel in (p_manifest.get("modules") or {}).items():
                    if not isinstance(m_rel, str) or not (repo_root / m_rel).is_file():
                        errors.append(
                            f"[MANIFEST_BROKEN_REF] {pm_path} modules.{m_key} -> {m_rel!r}"
                        )

    # --- 2. Load authorities (5L) ---
    auth_path = repo_root / (catalogs_meta.get("authorities", {}).get("path") or "framework/catalogs/authorities/decision-rights.yaml")
    auth_data = _load_yaml(auth_path, repo_root, errors) if auth_path.is_file() else None
    valid_act_ids: set[str] = set()
    if isinstance(auth_data, dict):
        acts = auth_data.get("acts") or []
        valid_act_ids = set(_check_unique_ids(acts, "id", str(auth_path.relative_to(repo_root)), errors))
        metrics["authorities"] = len(valid_act_ids)
        if auth_data.get("total_acts") != len(acts):
            errors.append(
                f"[COUNT_MISMATCH] {auth_path.relative_to(repo_root)}: "
                f"total_acts={auth_data.get('total_acts')} != actual {len(acts)}"
            )
        declared_count = catalogs_meta.get("authorities", {}).get("item_count")
        if declared_count is not None and declared_count != len(acts):
            errors.append(
                f"[MANIFEST_COUNT_MISMATCH] authorities item_count={declared_count} != actual {len(acts)}"
            )

    # --- 3. Load architecture patterns (7A) + index completeness ---
    pat_meta = catalogs_meta.get("architecture_patterns") or {}
    pat_index_path = repo_root / (pat_meta.get("index") or "framework/catalogs/architecture-patterns/index.yaml")
    pat_modules = [repo_root / m for m in (pat_meta.get("modules") or []) if (repo_root / m).is_file()]

    patterns_by_id: dict[str, dict[str, Any]] = {}
    pattern_module_by_id: dict[str, str] = {}
    for mod_path in pat_modules:
        mod_data = _load_yaml(mod_path, repo_root, errors)
        if not isinstance(mod_data, dict) or not isinstance(mod_data.get("patterns"), list):
            errors.append(f"[INVALID_PATTERN_MODULE] {mod_path.relative_to(repo_root)} missing patterns list")
            continue
        for pat in mod_data["patterns"]:
            pid = pat.get("id")
            if not isinstance(pid, str) or not pid.strip():
                errors.append(f"[MISSING_PATTERN_ID] {mod_path.relative_to(repo_root)}")
                continue
            if pid in patterns_by_id:
                errors.append(f"[DUPLICATE_PATTERN_ID] {pid} in {mod_path.relative_to(repo_root)}")
                continue
            patterns_by_id[pid] = pat
            pattern_module_by_id[pid] = mod_path.name

            missing_fields = [
                f for f in REQUIRED_PATTERN_FIELDS if f not in pat or pat[f] in (None, "", [])
            ]
            if missing_fields:
                errors.append(
                    f"[INCOMPLETE_PATTERN] {pid} in {mod_path.relative_to(repo_root)} "
                    f"missing fields: {', '.join(missing_fields)}"
                )
            for field_name in REQUIRED_PATTERN_FIELDS:
                val = pat.get(field_name)
                if isinstance(val, str) and val.strip().lower() in PLACEHOLDER_VALUES:
                    errors.append(
                        f"[PLACEHOLDER_VALUE] {pid}.{field_name} in {mod_path.relative_to(repo_root)}"
                    )

    valid_pattern_ids = set(patterns_by_id.keys())
    metrics["patterns"] = len(valid_pattern_ids)
    if pat_meta.get("item_count") is not None and pat_meta["item_count"] != len(valid_pattern_ids):
        errors.append(
            f"[MANIFEST_COUNT_MISMATCH] architecture_patterns item_count={pat_meta['item_count']} "
            f"!= actual {len(valid_pattern_ids)}"
        )

    if pat_index_path.is_file():
        pat_idx = _load_yaml(pat_index_path, repo_root, errors)
        if isinstance(pat_idx, dict):
            routing = pat_idx.get("routing_table") or []
            idx_ids = _check_unique_ids(routing, "id", str(pat_index_path.relative_to(repo_root)), errors)
            idx_id_set = set(idx_ids)
            if idx_id_set != valid_pattern_ids:
                missing_in_idx = sorted(valid_pattern_ids - idx_id_set)
                extra_in_idx = sorted(idx_id_set - valid_pattern_ids)
                errors.append(
                    f"[ARCH_INDEX_INCOMPLETE] {pat_index_path.relative_to(repo_root)}: "
                    f"missing={missing_in_idx}, unknown={extra_in_idx}"
                )
            for row in routing:
                rid = row.get("id")
                if rid not in patterns_by_id:
                    continue
                pat = patterns_by_id[rid]
                if row.get("name") != pat.get("name"):
                    errors.append(
                        f"[ARCH_INDEX_NAME_MISMATCH] {rid}: index={row.get('name')!r} != catalog={pat.get('name')!r}"
                    )
                if row.get("family") != pat.get("family"):
                    errors.append(
                        f"[ARCH_INDEX_FAMILY_MISMATCH] {rid}: index={row.get('family')!r} != catalog={pat.get('family')!r}"
                    )
                if row.get("module") != pattern_module_by_id[rid]:
                    errors.append(
                        f"[ARCH_INDEX_MODULE_MISMATCH] {rid}: index={row.get('module')!r} "
                        f"!= actual {pattern_module_by_id[rid]!r}"
                    )

    # --- 4. Load risks (7B) + risk index completeness ---
    risk_meta = catalogs_meta.get("risks_and_mitigations") or {}
    risk_index_path = repo_root / (risk_meta.get("index") or "framework/catalogs/risks-and-mitigations/index.yaml")
    risks_path = repo_root / "framework/catalogs/risks-and-mitigations/risks.yaml"
    matrix_path = repo_root / "framework/catalogs/risks-and-mitigations/pattern-risk-matrix.yaml"

    risks_by_id: dict[str, dict[str, Any]] = {}
    if risks_path.is_file():
        risks_data = _load_yaml(risks_path, repo_root, errors)
        if isinstance(risks_data, dict):
            risk_list = risks_data.get("risks") or []
            _check_unique_ids(risk_list, "id", str(risks_path.relative_to(repo_root)), errors)
            for r in risk_list:
                if isinstance(r.get("id"), str):
                    risks_by_id[r["id"]] = r
            if risks_data.get("total_risks") != len(risk_list):
                errors.append(
                    f"[COUNT_MISMATCH] {risks_path.relative_to(repo_root)}: "
                    f"total_risks={risks_data.get('total_risks')} != actual {len(risk_list)}"
                )
    valid_risk_ids = set(risks_by_id.keys())
    metrics["risks"] = len(valid_risk_ids)
    if risk_meta.get("item_count") is not None and risk_meta["item_count"] != len(valid_risk_ids):
        errors.append(
            f"[MANIFEST_COUNT_MISMATCH] risks_and_mitigations item_count={risk_meta['item_count']} "
            f"!= actual {len(valid_risk_ids)}"
        )

    if risk_index_path.is_file():
        r_idx = _load_yaml(risk_index_path, repo_root, errors)
        if isinstance(r_idx, dict):
            fam_ids: list[str] = []
            for fam in r_idx.get("risk_families") or []:
                f_list = fam.get("ids") or []
                if fam.get("count") != len(f_list):
                    errors.append(
                        f"[RISK_INDEX_FAMILY_COUNT] {fam.get('code_prefix')}: "
                        f"count={fam.get('count')} != actual {len(f_list)}"
                    )
                fam_ids.extend(f_list)
            if len(fam_ids) != len(set(fam_ids)):
                errors.append(f"[RISK_INDEX_DUPLICATE] duplicate risk ID in {risk_index_path.relative_to(repo_root)}")
            if r_idx.get("total_risks") != len(fam_ids):
                errors.append(
                    f"[RISK_INDEX_TOTAL_MISMATCH] total_risks={r_idx.get('total_risks')} != actual {len(fam_ids)}"
                )
            if set(fam_ids) != valid_risk_ids:
                errors.append(
                    f"[RISK_INDEX_MISMATCH] missing={sorted(valid_risk_ids - set(fam_ids))}, "
                    f"unknown={sorted(set(fam_ids) - valid_risk_ids)}"
                )

    # --- 5. Pattern <-> Risk bidirectional consistency across ALL 3 representations ---
    pattern_links_from_catalog: dict[str, tuple[set[str], set[str]]] = {}
    for pid, pat in sorted(patterns_by_id.items()):
        rm = pat.get("risks_and_mitigations") or {}
        prim_list = rm.get("primary_risks") or []
        sec_list = rm.get("secondary_risks") or []
        if len(prim_list) != len(set(prim_list)):
            errors.append(f"[PATTERN_DUP_PRIMARY_RISK] {pid}: duplicate primary_risks")
        if len(sec_list) != len(set(sec_list)):
            errors.append(f"[PATTERN_DUP_SECONDARY_RISK] {pid}: duplicate secondary_risks")
        prim_set, sec_set = set(prim_list), set(sec_list)
        overlap = prim_set & sec_set
        if overlap:
            errors.append(
                f"[PATTERN_RISK_OVERLAP] {pid}: risks in both primary and secondary: {sorted(overlap)}"
            )
        unknown_r = (prim_set | sec_set) - valid_risk_ids
        if unknown_r:
            errors.append(
                f"[PATTERN_UNKNOWN_RISK] {pid}: references unknown risk(s) {sorted(unknown_r)}"
            )
        pattern_links_from_catalog[pid] = (prim_set, sec_set)

    # Validate pattern-risk-matrix.yaml against pattern catalog & valid_risk_ids
    if matrix_path.is_file():
        m_data = _load_yaml(matrix_path, repo_root, errors)
        if isinstance(m_data, dict):
            mappings = m_data.get("mappings") or []
            m_ids = _check_unique_ids(mappings, "pattern_id", str(matrix_path.relative_to(repo_root)), errors)
            m_id_set = set(m_ids)
            if m_id_set != valid_pattern_ids:
                errors.append(
                    f"[MATRIX_PATTERN_MISMATCH] {matrix_path.relative_to(repo_root)}: "
                    f"missing={sorted(valid_pattern_ids - m_id_set)}, unknown={sorted(m_id_set - valid_pattern_ids)}"
                )
            for entry in mappings:
                pid = entry.get("pattern_id")
                m_prim_list = entry.get("primary_risks") or []
                m_sec_list = entry.get("secondary_risks") or []
                if len(m_prim_list) != len(set(m_prim_list)):
                    errors.append(f"[MATRIX_DUP_PRIMARY_RISK] {pid}")
                if len(m_sec_list) != len(set(m_sec_list)):
                    errors.append(f"[MATRIX_DUP_SECONDARY_RISK] {pid}")
                m_prim, m_sec = set(m_prim_list), set(m_sec_list)
                if m_prim & m_sec:
                    errors.append(
                        f"[MATRIX_RISK_OVERLAP] {pid}: risks in both primary and secondary: {sorted(m_prim & m_sec)}"
                    )
                unknown_mr = (m_prim | m_sec) - valid_risk_ids
                if unknown_mr:
                    errors.append(
                        f"[MATRIX_UNKNOWN_RISK] {pid}: references unknown risk(s) {sorted(unknown_mr)}"
                    )
                if pid in pattern_links_from_catalog:
                    c_prim, c_sec = pattern_links_from_catalog[pid]
                    if m_prim != c_prim:
                        errors.append(
                            f"[MATRIX_CATALOG_PRIMARY_MISMATCH] {pid}: "
                            f"matrix={sorted(m_prim)} != catalog={sorted(c_prim)}"
                        )
                    if m_sec != c_sec:
                        errors.append(
                            f"[MATRIX_CATALOG_SECONDARY_MISMATCH] {pid}: "
                            f"matrix={sorted(m_sec)} != catalog={sorted(c_sec)}"
                        )
                if pid in patterns_by_id and entry.get("pattern_name") != patterns_by_id[pid].get("name"):
                    errors.append(
                        f"[MATRIX_NAME_MISMATCH] {pid}: matrix={entry.get('pattern_name')!r} "
                        f"!= catalog={patterns_by_id[pid].get('name')!r}"
                    )

    # Validate risks.yaml -> pattern references & exact bidirectional parity
    catalog_edges: set[tuple[str, str]] = {
        (pid, rid)
        for pid, (p_set, s_set) in pattern_links_from_catalog.items()
        for rid in (p_set | s_set)
    }
    risk_edges: set[tuple[str, str]] = set()
    for rid, risk in sorted(risks_by_id.items()):
        rp_list = risk.get("related_patterns") or []
        if len(rp_list) != len(set(rp_list)):
            errors.append(f"[RISK_DUP_PATTERN] {rid}: duplicate related_patterns")
        unknown_p = set(rp_list) - valid_pattern_ids
        if unknown_p:
            errors.append(f"[RISK_UNKNOWN_PATTERN] {rid}: unknown pattern(s) {sorted(unknown_p)}")
        for pid in rp_list:
            risk_edges.add((pid, rid))

        # Authority refs in risks.yaml
        r_acts = set(risk.get("related_5l") or [])
        if valid_act_ids:
            unknown_acts = r_acts - valid_act_ids
            if unknown_acts:
                errors.append(f"[RISK_UNKNOWN_ACT] {rid}: unknown authority act(s) {sorted(unknown_acts)}")

    if catalog_edges != risk_edges:
        only_in_patterns = sorted(catalog_edges - risk_edges)
        only_in_risks = sorted(risk_edges - catalog_edges)
        if only_in_patterns:
            errors.append(
                f"[BIDIRECTIONAL_MISMATCH_PAT_ONLY] pattern->risk links missing in risks.yaml: {only_in_patterns[:10]}"
            )
        if only_in_risks:
            errors.append(
                f"[BIDIRECTIONAL_MISMATCH_RISK_ONLY] risk->pattern links missing in patterns: {only_in_risks[:10]}"
            )
    metrics["pattern_risk_links"] = len(catalog_edges)

    # --- 6. Criteria (7D) cross-references ---
    crit_path = repo_root / (catalogs_meta.get("evaluation_criteria", {}).get("path") or "framework/catalogs/evaluation-criteria/criteria.yaml")
    valid_crit_ids: set[str] = set()
    if crit_path.is_file():
        crit_data = _load_yaml(crit_path, repo_root, errors)
        if isinstance(crit_data, dict):
            crit_list = crit_data.get("criteria") or []
            valid_crit_ids = set(_check_unique_ids(crit_list, "id", str(crit_path.relative_to(repo_root)), errors))
            metrics["criteria"] = len(valid_crit_ids)
            declared_cc = catalogs_meta.get("evaluation_criteria", {}).get("item_count")
            if declared_cc is not None and declared_cc != len(crit_list):
                errors.append(
                    f"[MANIFEST_COUNT_MISMATCH] evaluation_criteria item_count={declared_cc} != actual {len(crit_list)}"
                )
            for c in crit_list:
                cid = c.get("id")
                if valid_act_ids:
                    unk_a = set(c.get("related_acts") or []) - valid_act_ids
                    if unk_a:
                        errors.append(f"[CRITERION_UNKNOWN_ACT] {cid}: {sorted(unk_a)}")
                unk_r = set(c.get("related_risks") or []) - valid_risk_ids
                if unk_r:
                    errors.append(f"[CRITERION_UNKNOWN_RISK] {cid}: {sorted(unk_r)}")
                unk_p = set(c.get("applicable_patterns") or []) - valid_pattern_ids
                if unk_p:
                    errors.append(f"[CRITERION_UNKNOWN_PATTERN] {cid}: {sorted(unk_p)}")

    for pid, pat in sorted(patterns_by_id.items()):
        unk_c = set(pat.get("evaluation_criteria") or []) - valid_crit_ids
        if unk_c:
            errors.append(f"[PATTERN_UNKNOWN_CRITERION] {pid}: {sorted(unk_c)}")

    # --- 7. Enterprise principles cross-references ---
    eap_path = repo_root / (catalogs_meta.get("enterprise_principles", {}).get("path") or "framework/catalogs/enterprise-principles.yaml")
    if eap_path.is_file():
        eap_data = _load_yaml(eap_path, repo_root, errors)
        if isinstance(eap_data, dict):
            principles = eap_data.get("principles") or []
            _check_unique_ids(principles, "id", str(eap_path.relative_to(repo_root)), errors)
            metrics["enterprise_principles"] = len(principles)
            for pr in principles:
                pr_id = pr.get("id")
                unk_p = set(pr.get("related_patterns") or []) - valid_pattern_ids
                if unk_p:
                    errors.append(f"[PRINCIPLE_UNKNOWN_PATTERN] {pr_id}: {sorted(unk_p)}")
                if valid_act_ids:
                    unk_a = set(pr.get("related_acts") or []) - valid_act_ids
                    if unk_a:
                        errors.append(f"[PRINCIPLE_UNKNOWN_ACT] {pr_id}: {sorted(unk_a)}")

    # --- 8. Knowledge governance unique IDs ---
    kg_path = repo_root / (catalogs_meta.get("knowledge_governance", {}).get("path") or "framework/catalogs/knowledge-governance.yaml")
    if kg_path.is_file():
        kg_data = _load_yaml(kg_path, repo_root, errors)
        if isinstance(kg_data, dict):
            sources = (kg_data.get("watch_source_types") or {}).get("sources") or []
            _check_unique_ids(sources, "id", str(kg_path.relative_to(repo_root)), errors)

    # --- 9. Optional AWS pack cross-references ---
    aws_10c_path = repo_root / "providers/aws/well-architected/applicability-controls-10c.yaml"
    if aws_10c_path.is_file():
        c10_data = _load_yaml(aws_10c_path, repo_root, errors)
        if isinstance(c10_data, dict):
            controls = c10_data.get("controls") or []
            _check_unique_ids(controls, "id", str(aws_10c_path.relative_to(repo_root)), errors)
            metrics["aws_controls"] = len(controls)
            for ctrl in controls:
                if valid_act_ids:
                    unk_a = set(ctrl.get("local_acts") or []) - valid_act_ids
                    if unk_a:
                        errors.append(f"[AWS_10C_UNKNOWN_ACT] {ctrl.get('id')}: {sorted(unk_a)}")

    aws_video_path = repo_root / "providers/aws/references/methodological-video-guidance.yaml"
    if aws_video_path.is_file():
        vid_data = _load_yaml(aws_video_path, repo_root, errors)
        if isinstance(vid_data, dict):
            for ch in vid_data.get("methodological_chapters") or []:
                unk_p = set(ch.get("related_patterns") or []) - valid_pattern_ids
                if unk_p:
                    errors.append(f"[AWS_VIDEO_UNKNOWN_PATTERN] {ch.get('chapter_ref')}: {sorted(unk_p)}")
                unk_c = set(ch.get("related_criteria") or []) - valid_crit_ids
                if unk_c:
                    errors.append(f"[AWS_VIDEO_UNKNOWN_CRITERION] {ch.get('chapter_ref')}: {sorted(unk_c)}")

    # --- 10. Provider neutrality enforcement across neutral core catalogs ---
    neutral_catalog_files = [
        eap_path,
        pat_index_path,
        *pat_modules,
        risk_index_path,
        risks_path,
        matrix_path,
        crit_path,
        auth_path,
    ]
    for n_path in neutral_catalog_files:
        if not n_path.is_file():
            continue
        content = n_path.read_text(encoding="utf-8")
        match = AWS_PROVIDER_TERMS_RE.search(content)
        if match:
            errors.append(
                f"[PROVIDER_NEUTRALITY_VIOLATION] {n_path.relative_to(repo_root)} "
                f"contains provider-specific term {match.group(0)!r}"
            )

    return metrics, valid_act_ids


def validate_semantic_consistency_r09_to_r13(
    repo_root: pathlib.Path, errors: list[str]
) -> dict[str, int]:
    """Mechanical consistency checks for REV-R09 through REV-R13."""
    stats = {
        "files_checked": 0,
        "pattern_refs_checked": 0,
        "structured_pattern_labels_checked": 0,
        "qualified_namespace_refs_checked": 0,
        "r11_capability_dimensions_verified": 0,
        "r12_isolation_checks_passed": 0,
        "r13_adaptive_questioning_checks_passed": 0,
        "r14_interaction_contract_checks_passed": 0,
        "r15_to_r18_expert_discovery_checks_passed": 0,
    }

    pat_index_path = repo_root / "framework/catalogs/architecture-patterns/index.yaml"
    risks_path = repo_root / "framework/catalogs/risks-and-mitigations/risks.yaml"
    canonical_patterns: dict[str, str] = {}
    if pat_index_path.is_file():
        idx_data = _load_yaml(pat_index_path, repo_root, [])
        if isinstance(idx_data, dict):
            for row in idx_data.get("routing_table") or []:
                pid = row.get("id")
                pname = row.get("name")
                if isinstance(pid, str) and isinstance(pname, str):
                    canonical_patterns[pid] = pname

    colliding_r_ids: set[str] = set()
    if risks_path.is_file():
        risks_data = _load_yaml(risks_path, repo_root, [])
        if isinstance(risks_data, dict):
            for r in risks_data.get("risks") or []:
                rid = r.get("id")
                if isinstance(rid, str) and re.fullmatch(r"R\d{2}", rid):
                    colliding_r_ids.add(rid)

    target_dirs = [
        repo_root / "framework" / "skills",
        repo_root / "framework" / "policies",
        repo_root / "framework" / "templates",
        repo_root / "evals",
        repo_root / "profiles" / "examples",
    ]
    target_files: list[pathlib.Path] = []
    for base in target_dirs:
        if base.is_dir():
            target_files.extend(
                sorted(
                    p
                    for p in base.rglob("*")
                    if p.is_file() and p.suffix.lower() in {".md", ".csv", ".yaml", ".yml"}
                )
            )
    catalog_readme = repo_root / "framework/catalogs/README.md"
    if catalog_readme.is_file():
        target_files.append(catalog_readme)

    # Anti-confusion pairs reflecting the authoritative 7A index (REV-R09)
    forbidden_semantic_pairs: list[tuple[str, re.Pattern[str], str]] = [
        (
            "P01",
            re.compile(
                r"(?:`?P01`?\s*(?:[:—–\-]\s*|\(\s*)?(?:moteur\s+de\s+)?r[eè]gles\s+(?:d[eé]terministes\s+)?versionn[eé]es|r[eè]gles\s+(?:d[eé]terministes\s+)?versionn[eé]es\s*\(\s*`?P01`?\s*\))",
                re.IGNORECASE,
            ),
            "P01 is 'Maintien ou simplification du parcours' (versioned rules are P02)",
        ),
        (
            "P02",
            re.compile(
                r"(?:`?P02`?\s*(?:[:—–\-]\s*|\(\s*)?(?:workflow|processus\s+orchestr[eé])|(?:workflow|processus\s+orchestr[eé])[^.\n]{0,20}\(\s*`?P02`?\s*\))",
                re.IGNORECASE,
            ),
            "P02 is 'Règles déterministes versionnées' (fixed-step workflow is P06)",
        ),
        (
            "P03",
            re.compile(
                r"(?:`?P03`?\s*(?:[:—–\-]\s*|\(\s*)?(?:projection\s+[eé]v[eé]nementielle|recherche\s+lexicale))",
                re.IGNORECASE,
            ),
            "P03 is 'Lecture directe de la source métier' (projection is P04, lexical search is P05)",
        ),
        (
            "P04",
            re.compile(
                r"`?P04`?\s*(?:[:—–\-]\s*|\(\s*)?lecture\s+directe",
                re.IGNORECASE,
            ),
            "P04 is 'Projection événementielle ou synchronisation planifiée' (direct lookup is P03)",
        ),
        (
            "P05",
            re.compile(
                r"`?P05`?\s*(?:[:—–\-]\s*|\(\s*)?(?:workflow|processus\s+orchestr[eé])",
                re.IGNORECASE,
            ),
            "P05 is 'Recherche lexicale avec filtres' (fixed-step workflow is P06)",
        ),
        (
            "P06",
            re.compile(
                r"`?P06`?\s*(?:[:—–\-]\s*|\(\s*)?APIs\s+existantes",
                re.IGNORECASE,
            ),
            "P06 is 'Processus orchestré à étapes fixes' (existing APIs are EAP-06)",
        ),
    ]

    pattern_id_re = re.compile(r"\b(P\d{2})\b")
    structured_label_re = re.compile(
        r"(?:\*\*?)?`?(P\d{2})`?(?:\*\*?)?\s*(?:—|--|–|\()\s*\*([^*]+)\*"
    )
    bare_r_id_re = re.compile(r"(?<![A-Za-z0-9_:-])(R\d{2})(?![A-Za-z0-9_])")
    qualified_ns_re = re.compile(
        r"\b(?:RSK|REV)-(?:R\d{2}(?:\.\d+)?|DA\d{2}|DC\d{2}|EV\d{2}|RG\d{2}|GE\d{2}|AG\d{2}|OP\d{2}|CO\d{2})\b"
    )

    for path in target_files:
        rel = path.relative_to(repo_root)
        text = path.read_text(encoding="utf-8")
        stats["files_checked"] += 1

        # REV-R09-A: Every Pxx identifier must exist in the authoritative catalog
        if canonical_patterns:
            for match in pattern_id_re.finditer(text):
                pid = match.group(1)
                stats["pattern_refs_checked"] += 1
                if pid not in canonical_patterns:
                    errors.append(
                        f"[UNKNOWN_PATTERN_REF] {rel}: pattern ID {pid!r} not in architecture-patterns/index.yaml"
                    )

            # REV-R09-B: Structured canonical labels `Pxx — *Canonical Name*` or `**`Pxx`** (*Canonical Name*)`
            for match in structured_label_re.finditer(text):
                pid, label = match.group(1), match.group(2).strip()
                stats["structured_pattern_labels_checked"] += 1
                expected = canonical_patterns.get(pid)
                if expected and not label.lower().startswith(expected.lower()):
                    errors.append(
                        f"[PATTERN_LABEL_MISMATCH] {rel}: {pid} labeled {label!r}, "
                        f"expected canonical name starting with {expected!r}"
                    )

            # REV-R09-C: Detect known P01..P06 semantic swaps
            for pid, bad_re, explanation in forbidden_semantic_pairs:
                if pid in canonical_patterns and bad_re.search(text):
                    errors.append(f"[PATTERN_SEMANTIC_CONFLICT] {rel}: {explanation}")

        # REV-R10: Require explicit RSK- or REV- namespace qualification on colliding R01..R11 codes
        stats["qualified_namespace_refs_checked"] += len(qualified_ns_re.findall(text))
        for match in bare_r_id_re.finditer(text):
            rid = match.group(1)
            if rid in colliding_r_ids:
                errors.append(
                    f"[AMBIGUOUS_IDENTIFIER_UNQUALIFIED] {rel}: bare {rid!r} collides between "
                    f"7B risks and review findings; qualify explicitly as RSK-{rid} or REV-{rid}"
                )

    # REV-R11: G01 and frame-mandate SKILL.md must separate all 6 capability qualification dimensions
    required_capability_dimensions = (
        "enterprise_policy_status",
        "confirmed_existence",
        "mandate_availability",
        "usage_authorization",
        "technical_suitability",
        "supporting_evidence",
    )
    for cap_rel in (
        "framework/templates/G01_framing.md",
        "framework/skills/frame-mandate/SKILL.md",
    ):
        cap_path = repo_root / cap_rel
        if cap_path.is_file():
            cap_text = cap_path.read_text(encoding="utf-8")
            missing_dims = [d for d in required_capability_dimensions if d not in cap_text]
            if missing_dims:
                errors.append(
                    f"[MISSING_CAPABILITY_DIMENSION_R11] {cap_rel}: missing enterprise capability "
                    f"qualification dimension(s): {', '.join(missing_dims)}"
                )
            else:
                stats["r11_capability_dimensions_verified"] += len(required_capability_dimensions)

    # REV-R12 / REV-R12.1: Shared fail-closed isolated runner + all demo guides
    shared_runner = repo_root / "evals/human-protocols/run-isolated-skill-eval.sh"
    compat_runner = repo_root / "evals/human-protocols/run-isolated-frame-mandate-eval.sh"

    if not shared_runner.is_file():
        errors.append(
            "[EVAL_ISOLATION_VIOLATION] Missing shared fail-closed isolated evaluation runner: "
            "evals/human-protocols/run-isolated-skill-eval.sh"
        )
    else:
        shared_text = shared_runner.read_text(encoding="utf-8")
        if "set -euo pipefail" not in shared_text or "mktemp -d" not in shared_text or "chmod -R a-w" not in shared_text:
            errors.append(
                "[EVAL_ISOLATION_VIOLATION] evals/human-protocols/run-isolated-skill-eval.sh "
                "must enforce fail-closed strict mode (`set -euo pipefail`), `mktemp -d`, and `chmod -R a-w`"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

        if re.search(r"^\s*claude\b[^\n]*--add-dir\b", shared_text, flags=re.MULTILINE):
            errors.append(
                "[EVAL_ISOLATION_VIOLATION] evals/human-protocols/run-isolated-skill-eval.sh "
                "must never invoke `claude --add-dir`"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

    if not compat_runner.is_file():
        errors.append(
            "[EVAL_ISOLATION_VIOLATION] Missing backward-compatible frame-mandate runner wrapper: "
            "evals/human-protocols/run-isolated-frame-mandate-eval.sh"
        )
    else:
        compat_text = compat_runner.read_text(encoding="utf-8")
        if "set -euo pipefail" not in compat_text or "run-isolated-skill-eval.sh" not in compat_text:
            errors.append(
                "[EVAL_ISOLATION_VIOLATION] evals/human-protocols/run-isolated-frame-mandate-eval.sh "
                "must enforce `set -euo pipefail` and delegate to run-isolated-skill-eval.sh"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

    protocols_dir = repo_root / "evals/human-protocols"
    demo_guides = sorted(protocols_dir.glob("*-demo-guide.md")) if protocols_dir.is_dir() else []
    for demo_guide in demo_guides:
        demo_rel = demo_guide.relative_to(repo_root)
        demo_text = demo_guide.read_text(encoding="utf-8")
        if re.search(r"^\s*claude\b[^\n]*--add-dir\b", demo_text, flags=re.MULTILINE):
            errors.append(
                f"[EVAL_ISOLATION_VIOLATION] {demo_rel} "
                "must not invoke `claude --add-dir` (exposes repository evals/ and docs/)"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

        if (
            "run-isolated-skill-eval.sh" not in demo_text
            and "run-isolated-frame-mandate-eval.sh" not in demo_text
        ):
            errors.append(
                f"[EVAL_ISOLATION_VIOLATION] {demo_rel} "
                "must delegate preparation and launch to the shared isolated runner"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

        if "--add-dir" not in demo_text or "lecture seule" not in demo_text.lower():
            errors.append(
                f"[EVAL_ISOLATION_VIOLATION] {demo_rel} "
                "must explicitly warn that Claude Code `--add-dir` is not a read-only security boundary"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

        if re.search(r"(?:seul(?:e)?\s+`?mandate/?`?\s+est\s+inscriptible|seule\s+zone\s+inscriptible)", demo_text, re.IGNORECASE):
            errors.append(
                f"[EVAL_ISOLATION_VIOLATION] {demo_rel} "
                "must not claim that `chmod` alone guarantees `mandate/` is the only writable location (REV-R12.1)"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

        if re.search(r'\beval\s+"\$\(', demo_text):
            errors.append(
                f"[EVAL_ISOLATION_VIOLATION] {demo_rel} "
                "must not use unsafe `eval \"$(...)\"` command substitution (swallows prepare failures)"
            )
        else:
            stats["r12_isolation_checks_passed"] += 1

    # Structural neutrality contract check on canonical G08 template (AC05)
    g08_csv = repo_root / "framework/templates/G08_comparison.csv"
    if g08_csv.is_file():
        with g08_csv.open(encoding="utf-8", newline="") as fh:
            reader = csv.reader(fh)
            headers = next(reader, [])
        expected_whitelist = [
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
        ]
        if headers[:12] != expected_whitelist:
            errors.append(
                "[G08_WHITELIST_CONTRACT_VIOLATION] framework/templates/G08_comparison.csv "
                "first 12 columns must match the canonical REX primary whitelist"
            )
        forbidden_cols = {"avis", "verdict", "recommendation", "recommandation", "rank"}
        found_forbidden = [h for h in headers if h.strip().lower() in forbidden_cols]
        if found_forbidden:
            errors.append(
                "[G08_NEUTRALITY_VIOLATION] framework/templates/G08_comparison.csv "
                f"contains forbidden verdict/recommendation column(s): {found_forbidden}"
            )

    # REV-R13: Adaptive questioning (0 to 3 unresolved decision-changing questions + direct synthesis)
    mandatory_three_re = re.compile(
        r"(?:les\s+3\s+questions\s+d[eé]cisives|trois\s+questions\s+d[eé]cisives\s+obligatoires)",
        re.IGNORECASE,
    )
    g01_path = repo_root / "framework/templates/G01_framing.md"
    skill_path = repo_root / "framework/skills/frame-mandate/SKILL.md"
    for r13_path in (g01_path, skill_path):
        if r13_path.is_file():
            r13_text = r13_path.read_text(encoding="utf-8")
            rel = r13_path.relative_to(repo_root)
            if mandatory_three_re.search(r13_text):
                errors.append(
                    f"[MANDATORY_THREE_QUESTIONS_R13] {rel}: must not require mandatory 3 decisive questions "
                    "(use up to 3 unresolved decision-changing questions)"
                )
            else:
                stats["r13_adaptive_questioning_checks_passed"] += 1

    if g01_path.is_file():
        g01_text = g01_path.read_text(encoding="utf-8")
        if not re.search(r"`?0`?\s+[àa]\s+`?3`?", g01_text):
            errors.append(
                "[MISSING_ADAPTIVE_QUESTIONING_R13] framework/templates/G01_framing.md: "
                "must explicitly allow 0 to 3 unresolved decisive questions"
            )
        else:
            stats["r13_adaptive_questioning_checks_passed"] += 1

    if skill_path.is_file():
        skill_text = skill_path.read_text(encoding="utf-8")
        if not re.search(r"directement\s+[àa]\s+la\s+synth[eè]se", skill_text, re.IGNORECASE):
            errors.append(
                "[MISSING_ADAPTIVE_QUESTIONING_R13] framework/skills/frame-mandate/SKILL.md: "
                "must explicitly allow direct synthesis when the mandate is already sufficiently documented"
            )
        else:
            stats["r13_adaptive_questioning_checks_passed"] += 1

    # REV-R14.1 / REV-R14.2: Shared adaptive interaction contract & isolated sandbox projection
    policy_path = repo_root / "framework/policies/adaptive-interaction-policy.md"
    required_interaction_contract_attrs = (
        "question_id",
        "question",
        "purpose",
        "question_intent",
        "answer_type",
        "suggested_answers",
        "recommended_answer",
        "recommendation_rationale",
        "selection_constraints",
        "allow_custom_answer",
        "allow_unknown",
        "allow_defer",
        "allow_delegation",
        "decision_impact",
        "evidence_requirements",
    )
    required_interaction_answer_types = (
        "single_choice",
        "multiple_choice",
        "yes_no_unknown",
        "free_text",
        "numeric",
        "range",
        "prioritization",
        "confirmation",
        "proposal_validation",
    )
    if not policy_path.is_file():
        errors.append(
            "[MISSING_INTERACTION_POLICY_R14] Missing shared adaptive interaction policy: "
            "framework/policies/adaptive-interaction-policy.md"
        )
    else:
        policy_text = policy_path.read_text(encoding="utf-8")
        missing_attrs = [
            attr
            for attr in required_interaction_contract_attrs
            if not re.search(rf"`{re.escape(attr)}`", policy_text)
        ]
        if missing_attrs:
            errors.append(
                "[MISSING_INTERACTION_CONTRACT_ATTR_R14] framework/policies/adaptive-interaction-policy.md: "
                f"missing logical contract attribute(s): {', '.join(missing_attrs)}"
            )
        else:
            stats["r14_interaction_contract_checks_passed"] += len(required_interaction_contract_attrs)

        missing_types = [
            atype
            for atype in required_interaction_answer_types
            if not re.search(rf"`{re.escape(atype)}`", policy_text)
        ]
        if missing_types:
            errors.append(
                "[MISSING_INTERACTION_ANSWER_TYPE_R14] framework/policies/adaptive-interaction-policy.md: "
                f"missing supported answer_type(s): {', '.join(missing_types)}"
            )
        else:
            stats["r14_interaction_contract_checks_passed"] += len(required_interaction_answer_types)

    if shared_runner.is_file():
        runner_text = shared_runner.read_text(encoding="utf-8")
        if "framework/policies" not in runner_text or "adaptive-interaction-policy.md" not in runner_text:
            errors.append(
                "[EVAL_ISOLATION_POLICY_MISSING_R14] evals/human-protocols/run-isolated-skill-eval.sh "
                "must project and verify framework/policies/adaptive-interaction-policy.md in the isolated workspace"
            )
        else:
            stats["r14_interaction_contract_checks_passed"] += 1

    # REV-R14.3: Verify every relative Markdown link inside any skill also resolves when projected to .claude/skills/<name>/
    skills_root = repo_root / "framework" / "skills"
    if skills_root.is_dir():
        for skill_dir in sorted(d for d in skills_root.iterdir() if d.is_dir()):
            projected_skill_root = (repo_root / ".claude" / "skills" / skill_dir.name).resolve()
            for md_file in sorted(skill_dir.rglob("*.md")):
                rel_in_skill = md_file.relative_to(skill_dir)
                projected_md = projected_skill_root / rel_in_skill
                text = md_file.read_text(encoding="utf-8")
                stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
                for match in LINK_RE.finditer(stripped):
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
                    projected_resolved = (projected_md.parent / path_part).resolve()
                    try:
                        # Skill-internal relative link: map back into skill_dir
                        rel_target_in_skill = projected_resolved.relative_to(projected_skill_root)
                        actual_target = (skill_dir / rel_target_in_skill).resolve()
                    except ValueError:
                        # Cross-tree link: must resolve directly against workspace root (e.g. ../../../framework/...)
                        actual_target = projected_resolved
                    if not actual_target.exists():
                        errors.append(
                            f"[BROKEN_PROJECTED_SKILL_LINK_R14_3] {md_file.relative_to(repo_root)} -> {target} "
                            f"(resolves to {projected_resolved.relative_to(repo_root) if projected_resolved.is_relative_to(repo_root) else projected_resolved} "
                            f"when projected to .claude/skills/{skill_dir.name}/)"
                        )
                    else:
                        stats["r14_interaction_contract_checks_passed"] += 1

    # REV-R15..REV-R18: Shared expert discovery policy structural contract & runner enforcement
    expert_policy_path = repo_root / "framework/policies/expert-discovery-policy.md"
    required_priority_classes = (
        "Blocking",
        "High decision value",
        "Useful",
        "Deferrable",
        "Unnecessary",
    )
    required_stakeholder_preferences = (
        "Guided",
        "Collaborative",
        "Expert",
    )
    required_completion_states = (
        "Ready for framing",
        "Ready for provisional comparison",
        "Blocked pending evidence",
        "Blocked pending authorization",
        "Escalation required",
    )
    if not expert_policy_path.is_file():
        errors.append(
            "[MISSING_EXPERT_DISCOVERY_POLICY_R15] Missing shared expert discovery policy: "
            "framework/policies/expert-discovery-policy.md"
        )
    else:
        ep_text = expert_policy_path.read_text(encoding="utf-8")
        missing_priorities = [c for c in required_priority_classes if f"`{c}`" not in ep_text]
        if missing_priorities:
            errors.append(
                "[MISSING_PRIORITY_CLASS_R16] framework/policies/expert-discovery-policy.md: "
                f"missing qualitative priority class(es): {', '.join(missing_priorities)}"
            )
        else:
            stats["r15_to_r18_expert_discovery_checks_passed"] += len(required_priority_classes)

        missing_prefs = [p for p in required_stakeholder_preferences if f"`{p}`" not in ep_text]
        if missing_prefs:
            errors.append(
                "[MISSING_STAKEHOLDER_PREFERENCE_R18] framework/policies/expert-discovery-policy.md: "
                f"missing stakeholder interaction preference(s): {', '.join(missing_prefs)}"
            )
        else:
            stats["r15_to_r18_expert_discovery_checks_passed"] += len(required_stakeholder_preferences)

        missing_states = [s for s in required_completion_states if f"`{s}`" not in ep_text]
        if missing_states:
            errors.append(
                "[MISSING_COMPLETION_STATE_R15] framework/policies/expert-discovery-policy.md: "
                f"missing discovery completion state(s): {', '.join(missing_states)}"
            )
        else:
            stats["r15_to_r18_expert_discovery_checks_passed"] += len(required_completion_states)

    if shared_runner.is_file():
        runner_text = shared_runner.read_text(encoding="utf-8")
        if "expert-discovery-policy.md" not in runner_text:
            errors.append(
                "[EVAL_ISOLATION_POLICY_MISSING_R15] evals/human-protocols/run-isolated-skill-eval.sh "
                "must verify framework/policies/expert-discovery-policy.md in the isolated workspace"
            )
        else:
            stats["r15_to_r18_expert_discovery_checks_passed"] += 1

    return stats


def validate_conception_untouched(
    repo_root: pathlib.Path, base_ref: str | None, errors: list[str]
) -> str:
    if not base_ref:
        return "skipped (no --base-ref)"
    result = subprocess.run(
        ["git", "diff", "--name-only", base_ref, "--", "docs/design/conception/"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return f"skipped (git diff against {base_ref} unavailable)"
    changed = [line for line in result.stdout.splitlines() if line.strip()]
    if changed:
        errors.append(
            "[CONCEPTION_MODIFIED] Frozen archive docs/design/conception/ was modified: "
            + ", ".join(changed[:5])
        )
        return f"FAILED ({len(changed)} files modified)"
    return f"clean against {base_ref}"


def run_validation(
    repo_root: pathlib.Path = DEFAULT_REPO_ROOT,
    base_ref: str | None = "main",
) -> tuple[dict[str, Any], list[str]]:
    errors: list[str] = []

    md_count, links_count, refs_count = validate_markdown_links_and_refs(repo_root, errors)
    struct_counts = validate_structured_syntax(repo_root, errors)
    knowledge_metrics, valid_act_ids = validate_knowledge_integrity_r07(repo_root, errors)
    profiles_count = validate_profiles_r06(repo_root, valid_act_ids, errors)
    semantic_stats = validate_semantic_consistency_r09_to_r13(repo_root, errors)
    conception_status = validate_conception_untouched(repo_root, base_ref, errors)

    summary = {
        "validation_scope": "static_configuration_and_knowledge_integrity_only (not runtime enforcement)",
        "markdown_files_checked": md_count,
        "relative_links_checked": links_count,
        "design_refs_checked": refs_count,
        "structured_files_checked": struct_counts,
        "knowledge_integrity_r07": knowledge_metrics,
        "profiles_checked_r06": profiles_count,
        "semantic_consistency_r09_to_r13": semantic_stats,
        "skills_validation_note_r05": "Decoupled into dedicated scripts/ci/validate_skills.py & validate-agent-skills CI job",
        "conception_archive_status": conception_status,
        "error_count": len(errors),
    }
    return summary, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Static repository hygiene & knowledge integrity validator (A1-01, R05-R07)"
    )
    parser.add_argument(
        "--repo-root",
        default=str(DEFAULT_REPO_ROOT),
        help="Repository root directory to validate (default: repository root)",
    )
    parser.add_argument(
        "--base-ref",
        default="main",
        help="Git ref to verify docs/design/conception/ remains unmodified (pass '' to skip)",
    )
    args = parser.parse_args(argv)

    summary, errors = run_validation(
        repo_root=pathlib.Path(args.repo_root).resolve(),
        base_ref=args.base_ref or None,
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    if errors:
        print("\nValidation failures:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
