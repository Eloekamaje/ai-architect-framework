#!/usr/bin/env bash
set -euo pipefail

# Thin GitHub Copilot CLI host adapter installer / verifier / uninstaller (C1-02, ADR-004, ADR-006).
# Zero business logic: strictly projects canonical framework/skills/ into
# <target>/.agents/skills/ (default) or <target>/.github/skills/.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
ADAPTER_ID="copilot-cli"
SKILLS_REL=".agents/skills"
PROFILE_SRC="${SCRIPT_DIR}/cli-profile.recommended.json"

ACTION="install"
TARGET_DIR=""
MODE="copy"
WITH_PROFILE="false"
WITH_AWS="false"
FORCE="false"
VALIDATE_WORKSPACE="false"
PROFILE_PATH=""
KERNEL_BIN=""

usage() {
  cat <<'EOF'
Usage: install.sh --target <dir> [options]

Actions (mutually exclusive, default: install):
  --verify                        Verify SHA-256 parity of installed skills against framework/skills/
  --uninstall                     Remove ONLY adapter-installed artifacts without touching mandate data

Options:
  --target <dir>                  Target workspace or project directory (required)
  --skills-root <path>            Skill root: .agents/skills (default) or .github/skills
  --mode <copy|symlink>           Projection mode for skills (default: copy)
  --with-profile                  Install cli-profile.recommended.json alongside adapter state (C3)
  --with-aws                      Also project optional providers/aws/ read-only pack (F10)
  --force                         Overwrite an existing copilot-cli-profile.json when --with-profile is set
  --validate-workspace            After --uninstall, run architect-kernel validate on --target
  --profile <file>                Profile YAML for --validate-workspace
  --kernel-bin <path>             Explicit path to architect-kernel executable (optional)
  -h, --help                      Show this help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      [[ $# -ge 2 ]] || { echo "[ADAPTER_ERROR] --target requires a value" >&2; exit 2; }
      TARGET_DIR="$2"; shift 2 ;;
    --skills-root)
      [[ $# -ge 2 ]] || { echo "[ADAPTER_ERROR] --skills-root requires a value" >&2; exit 2; }
      SKILLS_REL="$2"; shift 2 ;;
    --mode)
      [[ $# -ge 2 ]] || { echo "[ADAPTER_ERROR] --mode requires copy or symlink" >&2; exit 2; }
      MODE="$2"; shift 2 ;;
    --verify)
      ACTION="verify"; shift ;;
    --uninstall)
      ACTION="uninstall"; shift ;;
    --with-profile)
      WITH_PROFILE="true"; shift ;;
    --with-aws)
      WITH_AWS="true"; shift ;;
    --force)
      FORCE="true"; shift ;;
    --validate-workspace)
      VALIDATE_WORKSPACE="true"; shift ;;
    --profile)
      [[ $# -ge 2 ]] || { echo "[ADAPTER_ERROR] --profile requires a file path" >&2; exit 2; }
      PROFILE_PATH="$2"; shift 2 ;;
    --kernel-bin)
      [[ $# -ge 2 ]] || { echo "[ADAPTER_ERROR] --kernel-bin requires a path" >&2; exit 2; }
      KERNEL_BIN="$2"; shift 2 ;;
    -h|--help)
      usage; exit 0 ;;
    *)
      echo "[ADAPTER_ERROR] Unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

if [[ -z "${TARGET_DIR}" ]]; then
  echo "[ADAPTER_ERROR] --target is required" >&2
  exit 2
fi

if [[ "${SKILLS_REL}" != ".agents/skills" && "${SKILLS_REL}" != ".github/skills" ]]; then
  echo "[ADAPTER_ERROR] Invalid --skills-root '${SKILLS_REL}' (expected .agents/skills or .github/skills)" >&2
  exit 2
fi

if [[ "${MODE}" != "copy" && "${MODE}" != "symlink" ]]; then
  echo "[ADAPTER_ERROR] Invalid --mode '${MODE}' (expected copy or symlink)" >&2
  exit 2
fi

if [[ ! -d "${TARGET_DIR}" ]]; then
  echo "[ADAPTER_ERROR] Target directory does not exist: ${TARGET_DIR}" >&2
  exit 2
fi

SKILLS_PARENT="${SKILLS_REL%%/*}"
STATE_REL="${SKILLS_PARENT}/.architect-framework-adapter.json"
CLI_PROFILE_REL="${SKILLS_PARENT}/copilot-cli-profile.json"
TARGET_ABS="$(cd "${TARGET_DIR}" && pwd)"

python3 - "${ACTION}" "${REPO_ROOT}" "${TARGET_ABS}" "${ADAPTER_ID}" "${SKILLS_REL}" \
  "${STATE_REL}" "${SKILLS_PARENT}" "${MODE}" "${WITH_PROFILE}" "${PROFILE_SRC}" \
  "${CLI_PROFILE_REL}" "${WITH_AWS}" "${FORCE}" <<'PY'
import hashlib
import json
import os
import pathlib
import shutil
import stat
import sys

(
    action,
    repo_root_s,
    target_s,
    adapter_id,
    skills_rel,
    state_rel,
    skills_parent,
    mode,
    with_profile_s,
    profile_src_s,
    cli_profile_rel,
    with_aws_s,
    force_s,
) = sys.argv[1:14]

repo_root = pathlib.Path(repo_root_s).resolve()
target = pathlib.Path(target_s).resolve()
state_file = target / state_rel
skills_src_root = repo_root / "framework" / "skills"
with_profile = with_profile_s == "true"
with_aws = with_aws_s == "true"
force = force_s == "true"

PROTECTED_MANDATE_NAMES = {
    "mandate.yaml",
    "HEAD.json",
    "decisions.jsonl",
    "audit.jsonl",
    "revisions",
    "handover",
    "proposals",
    ".locks",
    ".staging",
}


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_hashes(root: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for fname in sorted(filenames):
            fpath = pathlib.Path(dirpath) / fname
            rel = fpath.relative_to(root).as_posix()
            out[rel] = sha256_file(fpath)
    return out


def chmod_readonly_tree(path: pathlib.Path) -> None:
    if path.is_symlink():
        return
    if path.is_file():
        os.chmod(path, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
        return
    for dirpath, dirnames, filenames in os.walk(path, topdown=False):
        for fname in filenames:
            fp = pathlib.Path(dirpath) / fname
            if not fp.is_symlink():
                os.chmod(fp, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
        for dname in dirnames:
            dp = pathlib.Path(dirpath) / dname
            if not dp.is_symlink():
                os.chmod(dp, stat.S_IRUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)
    os.chmod(path, stat.S_IRUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)


def make_writable_tree(path: pathlib.Path) -> None:
    if path.is_symlink() or not path.exists():
        return
    if path.is_file():
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
        return
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IXUSR)
    for dirpath, dirnames, filenames in os.walk(path, topdown=True):
        for dname in dirnames:
            dp = pathlib.Path(dirpath) / dname
            if not dp.is_symlink():
                os.chmod(dp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IXUSR)
        for fname in filenames:
            fp = pathlib.Path(dirpath) / fname
            if not fp.is_symlink():
                os.chmod(fp, stat.S_IRUSR | stat.S_IWUSR)


def ensure_inside_target(path: pathlib.Path) -> None:
    try:
        path.relative_to(target)
    except ValueError as exc:
        raise RuntimeError(f"Refusing path outside target: {path}") from exc
    if path.parts and path.relative_to(target).parts[0] in PROTECTED_MANDATE_NAMES:
        raise RuntimeError(f"Refusing to touch protected mandate artifact: {path}")


def canonical_skills() -> list[pathlib.Path]:
    if not skills_src_root.is_dir():
        raise RuntimeError(f"Canonical skills directory not found: {skills_src_root}")
    dirs = sorted(p for p in skills_src_root.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if not dirs:
        raise RuntimeError(f"No canonical skills found under {skills_src_root}")
    return dirs


def do_install() -> None:
    skills = canonical_skills()
    if state_file.exists():
        raise RuntimeError(
            f"Adapter already installed at {target} ({state_rel} exists). Run --uninstall first."
        )

    # Fail-closed pre-flight checks BEFORE mutating any file under target.
    skills_dst_root = target / skills_rel
    for sdir in skills:
        dst = skills_dst_root / sdir.name
        if dst.exists() or dst.is_symlink():
            raise RuntimeError(f"Destination skill path already exists: {dst}")

    project_framework = not (target / "framework" / "manifest.json").exists()
    if project_framework:
        for sub in ("manifest.json", "policies", "catalogs", "templates", "schemas", "playbooks"):
            src_item = repo_root / "framework" / sub
            dst_item = target / "framework" / sub
            if not src_item.exists():
                raise RuntimeError(f"Missing canonical framework resource: {src_item}")
            if dst_item.exists() or dst_item.is_symlink():
                raise RuntimeError(f"Refusing to overwrite pre-existing path: {dst_item}")

    if with_aws and not (repo_root / "providers" / "aws").is_dir():
        raise RuntimeError(f"AWS provider pack not found: {repo_root / 'providers' / 'aws'}")

    if with_profile:
        p_dst = target / cli_profile_rel
        if p_dst.exists() and not force:
            raise RuntimeError(
                f"Refusing to overwrite existing {cli_profile_rel} without --force"
            )

    skills_dst_root.mkdir(parents=True, exist_ok=True)

    installed_paths: list[str] = []
    skill_hashes: dict[str, dict[str, str]] = {}

    for sdir in skills:
        dst = skills_dst_root / sdir.name
        if mode == "symlink":
            os.symlink(sdir, dst)
        else:
            shutil.copytree(sdir, dst, symlinks=False)
            chmod_readonly_tree(dst)
        installed_paths.append(dst.relative_to(target).as_posix())
        skill_hashes[sdir.name] = collect_hashes(sdir)

    # Project read-only framework context ONLY when target does not already have framework/.
    projected_framework_hashes: dict[str, str] = {}
    if project_framework:
        fw_dst = target / "framework"
        fw_dst.mkdir(parents=True, exist_ok=True)
        for sub in ("manifest.json", "policies", "catalogs", "templates", "schemas", "playbooks"):
            src_item = repo_root / "framework" / sub
            dst_item = fw_dst / sub
            if src_item.is_dir():
                shutil.copytree(src_item, dst_item, symlinks=False)
                chmod_readonly_tree(dst_item)
                for rel, digest in collect_hashes(src_item).items():
                    projected_framework_hashes[f"framework/{sub}/{rel}"] = digest
            else:
                shutil.copy2(src_item, dst_item)
                chmod_readonly_tree(dst_item)
                projected_framework_hashes[f"framework/{sub}"] = sha256_file(src_item)
            installed_paths.append(dst_item.relative_to(target).as_posix())

    if with_aws:
        aws_src = repo_root / "providers" / "aws"
        aws_dst = target / "providers" / "aws"
        if not aws_dst.exists():
            aws_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(aws_src, aws_dst, symlinks=False)
            chmod_readonly_tree(aws_dst)
            installed_paths.append(aws_dst.relative_to(target).as_posix())

    if with_profile:
        p_src = pathlib.Path(profile_src_s).resolve()
        p_dst = target / cli_profile_rel
        p_dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p_src, p_dst)
        installed_paths.append(p_dst.relative_to(target).as_posix())

    manifest = json.loads((repo_root / "framework" / "manifest.json").read_text(encoding="utf-8"))
    state_payload = {
        "schema_version": "1.0",
        "adapter_id": adapter_id,
        "framework_method_version": manifest.get("method_version", "unknown"),
        "mode": mode,
        "skills_rel": skills_rel,
        "with_profile": with_profile,
        "with_aws": with_aws,
        "installed_paths": installed_paths,
        "skill_hashes": skill_hashes,
        "projected_framework_hashes": projected_framework_hashes,
    }
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(state_payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "installed",
        "adapter_id": adapter_id,
        "target": str(target),
        "skills_root": skills_rel,
        "skills_count": len(skill_hashes),
        "mode": mode,
        "with_profile": with_profile,
        "with_aws": with_aws,
    }))


def do_verify() -> None:
    if not state_file.is_file():
        raise RuntimeError(f"Adapter state manifest not found: {state_file}")
    state = json.loads(state_file.read_text(encoding="utf-8"))
    if state.get("adapter_id") != adapter_id:
        raise RuntimeError(f"State manifest belongs to another adapter: {state.get('adapter_id')}")

    skills = canonical_skills()
    errors: list[str] = []
    for sdir in skills:
        expected = collect_hashes(sdir)
        dst = target / skills_rel / sdir.name
        if not dst.exists():
            errors.append(f"Missing installed skill: {dst}")
            continue
        actual = collect_hashes(dst)
        if actual != expected:
            errors.append(f"SHA-256 drift detected in skill '{sdir.name}'")

    for rel_path, expected_digest in state.get("projected_framework_hashes", {}).items():
        fp = target / rel_path
        if not fp.is_file():
            errors.append(f"Missing projected framework file: {rel_path}")
        elif sha256_file(fp) != expected_digest:
            errors.append(f"SHA-256 drift detected in projected framework file: {rel_path}")

    if errors:
        for err in errors:
            print(f"[ADAPTER_VERIFY_ERROR] {err}", file=sys.stderr)
        sys.exit(3)

    print(json.dumps({
        "status": "verified",
        "adapter_id": adapter_id,
        "target": str(target),
        "skills_root": skills_rel,
        "skills_verified": len(skills),
        "framework_files_verified": len(state.get("projected_framework_hashes", {})),
    }))


def do_uninstall() -> None:
    if not state_file.is_file():
        raise RuntimeError(f"Adapter state manifest not found: {state_file}")
    state = json.loads(state_file.read_text(encoding="utf-8"))
    if state.get("adapter_id") != adapter_id:
        raise RuntimeError(f"Refusing uninstall: state belongs to '{state.get('adapter_id')}'")

    removed: list[str] = []
    for rel in reversed(state.get("installed_paths", [])):
        if pathlib.Path(rel).is_absolute() or ".." in pathlib.Path(rel).parts:
            raise RuntimeError(f"Unsafe path in adapter state manifest: {rel}")
        p = target / rel
        ensure_inside_target(p)
        if p.is_symlink() or p.is_file():
            make_writable_tree(p)
            p.unlink()
            removed.append(rel)
        elif p.is_dir():
            make_writable_tree(p)
            shutil.rmtree(p)
            removed.append(rel)

    make_writable_tree(state_file)
    state_file.unlink()

    for maybe_empty in (
        target / skills_rel,
        target / skills_parent,
        target / "framework",
        target / "providers",
    ):
        if maybe_empty.is_dir() and not any(maybe_empty.iterdir()):
            maybe_empty.rmdir()

    print(json.dumps({
        "status": "uninstalled",
        "adapter_id": adapter_id,
        "target": str(target),
        "skills_root": skills_rel,
        "removed_count": len(removed),
    }))


try:
    if action == "install":
        do_install()
    elif action == "verify":
        do_verify()
    elif action == "uninstall":
        do_uninstall()
    else:
        raise RuntimeError(f"Unknown action: {action}")
except Exception as exc:  # noqa: BLE001
    print(f"[ADAPTER_ERROR] {exc}", file=sys.stderr)
    sys.exit(1)
PY

if [[ "${ACTION}" == "uninstall" && "${VALIDATE_WORKSPACE}" == "true" ]]; then
  if [[ -z "${PROFILE_PATH}" ]]; then
    echo "[ADAPTER_ERROR] --validate-workspace requires --profile <file>" >&2
    exit 2
  fi
  if [[ -n "${KERNEL_BIN}" ]]; then
    "${KERNEL_BIN}" validate --workspace "${TARGET_ABS}" --profile "${PROFILE_PATH}"
  elif command -v architect-kernel >/dev/null 2>&1; then
    architect-kernel validate --workspace "${TARGET_ABS}" --profile "${PROFILE_PATH}"
  else
    python3 -m architect_kernel validate --workspace "${TARGET_ABS}" --profile "${PROFILE_PATH}"
  fi
fi
