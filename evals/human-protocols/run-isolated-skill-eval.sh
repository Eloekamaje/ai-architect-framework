#!/usr/bin/env bash
# Single testable source of truth for isolated MVP-0A skill evaluation (REV-R12 / REV-R12.1).
#
# Supports single-skill evaluation (`--skill frame-mandate`, `--skill compare-options`,
# `--skill challenge-and-recommend`, `--skill handover-and-resume`) and continuity
# evaluation (repeatable `--skill`), using fail-closed preparation, verification, launch
# and safe cleanup of a unique temporary workspace outside the main Git repository (plus
# `--rex-blind` AC05 input guard).
#
# Security layer honesty (ADR-006):
# - Layer C1: SKILL.md / prompts provide methodological guidance only (no technical boundary).
# - Layer C3: Host tool restrictions (disabling WebFetch/WebSearch/MCP/shell, never passing
#             --add-dir to the repository) depend on host configuration and approvals.
# - Layer C4: Copying a strict whitelist into a unique temp dir outside REPO_ROOT and
#             applying `chmod -R a-w` to framework/, profiles/, optional providers/, and
#             .claude/skills/ reduces accidental writes, but `chmod` alone does NOT
#             guarantee that `mandate/` is the only writable location on a shared local
#             OS user account. Full read/write containment requires a dedicated container
#             or OS account without mounting REPO_ROOT.

set -euo pipefail
IFS=$'\n\t'
umask 077

SCRIPT_NAME="${EVAL_COMPAT_CREATOR:-run-isolated-skill-eval.sh}"
COMPAT_DIR_PREFIX="${EVAL_COMPAT_DIR_PREFIX:-}"
COMPAT_DEFAULT_SKILL="${EVAL_COMPAT_DEFAULT_SKILL:-frame-mandate}"

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
DEFAULT_REPO_ROOT="$(cd -- "${SCRIPT_DIR}/../.." && pwd -P)"

CREATED_EVAL_DIR=""
CREATED_SESSION_ID=""
AUTO_CLEANUP_ON_FAILURE="false"
ACTIVE_TMP_BASE_REAL=""
ACTIVE_REPO_ROOT_REAL=""

die() {
  printf '[EVAL_ISOLATION_ERROR] %s\n' "$*" >&2
  exit 1
}

usage() {
  cat <<'EOF'
Usage:
  run-isolated-skill-eval.sh <prepare|launch|run|cleanup> [options] [-- <claude_args...>]

Subcommands:
  prepare   Create and verify a unique isolated evaluation workspace (prints EVAL_DIR and EVAL_SESSION).
  launch    Re-verify an existing isolated workspace, cd into it, verify cwd, and launch Claude.
  run       Fail-closed prepare -> verify -> cd -> launch -> safe cleanup (unless --keep-workspace).
  cleanup   Safely delete ONLY a verified temporary workspace created by this script.

Options:
  --skill <frame-mandate|compare-options|challenge-and-recommend|handover-and-resume>
                                     Authorized MVP-0A skill to install (repeatable for continuity;
                                     default: frame-mandate).
  --mode <manual|agentic>            Evaluation mode (default: agentic).
  --profile <synthetic-manual|synthetic-agentic>
                                     Synthetic profile (must match --mode exclusively).
  --repo-root <dir>                  Repository root directory (default: auto-detected).
  --tmp-base <dir>                   Parent temp directory outside repo root (default: /tmp).
  --include-aws                      Include optional providers/aws/ pack (only for AWS scenarios).
  --rex-blind                        Fail-closed AC05 guard for blind REX inputs (rejects G09/G04/decisions
                                     and CSVs with Avis/verdict/recommendation headers).
  --mandate-input <path>             Copy a synthetic input file/dir into mandate/inputs/ (repeatable).
  --eval-dir <dir>                   Target workspace for `launch` or `cleanup`.
  --expected-session <token>         Required non-empty session token for `launch` or `cleanup`.
  --claude-cmd <executable>          Claude executable to launch (default: claude).
  --keep-workspace                   Keep workspace after `run` exits (prints WORKSPACE_KEPT & CLEANUP_CMD).
  -h, --help                         Show this help.
EOF
}

resolve_real_path() {
  local target="$1"
  local resolved=""
  if ! resolved="$(readlink -f -- "$target" 2>/dev/null)"; then
    return 1
  fi
  [ -n "$resolved" ] || return 1
  printf '%s\n' "$resolved"
}

is_inside_or_equal() {
  local child="$1"
  local parent="$2"
  [ "$child" = "$parent" ] || [[ "$child" == "${parent}/"* ]]
}

generate_session_id() {
  local token=""
  if command -v python3 >/dev/null 2>&1; then
    token="$(python3 -c 'import secrets; print(secrets.token_hex(16))')" || return 1
  elif [ -r /proc/sys/kernel/random/uuid ]; then
    token="$(tr -d '-' < /proc/sys/kernel/random/uuid)" || return 1
  else
    token="session-$$-$(date +%s)"
  fi
  [ -n "$token" ] || return 1
  printf '%s\n' "$token"
}

validate_skill_name() {
  local skill="$1"
  case "$skill" in
    frame-mandate|compare-options|challenge-and-recommend|handover-and-resume)
      return 0
      ;;
    *)
      die "Compétence non autorisée ou hors périmètre MVP-0A : '${skill}' (autorisées : frame-mandate, compare-options, challenge-and-recommend, handover-and-resume)."
      ;;
  esac
}

normalize_skills_csv() {
  local seen=()
  local s=""
  local existing=""
  local dup="false"
  for s in "$@"; do
    validate_skill_name "$s"
    dup="false"
    for existing in "${seen[@]+"${seen[@]}"}"; do
      if [ "$existing" = "$s" ]; then
        dup="true"
        break
      fi
    done
    if [ "$dup" = "false" ]; then
      seen+=("$s")
    fi
  done
  [ "${#seen[@]}" -ge 1 ] || die "Au moins une compétence autorisée est requise."
  local out=""
  local item=""
  for item in "${seen[@]}"; do
    if [ -n "$out" ]; then
      out="${out},${item}"
    else
      out="${item}"
    fi
  done
  printf '%s\n' "$out"
}

compute_dir_prefix() {
  local skills_csv="$1"
  if [ -n "$COMPAT_DIR_PREFIX" ]; then
    printf '%s\n' "$COMPAT_DIR_PREFIX"
    return 0
  fi
  if [[ "$skills_csv" == *,* ]]; then
    printf 'eval-continuity\n'
  else
    printf 'eval-%s\n' "$skills_csv"
  fi
}

is_valid_dir_basename() {
  local base_name="$1"
  local expected_mode="${2:-}"
  if [ -n "$expected_mode" ]; then
    [[ "$base_name" =~ ^eval-(frame-mandate|compare-options|challenge-and-recommend|handover-and-resume|continuity)-${expected_mode}-.+ ]]
  else
    [[ "$base_name" =~ ^eval-(frame-mandate|compare-options|challenge-and-recommend|handover-and-resume|continuity)-(manual|agentic)-.+ ]]
  fi
}

assert_rex_blind_clean() {
  local eval_dir_real="$1"
  local scan_root="${eval_dir_real}/mandate"
  [ -d "$scan_root" ] || return 0

  local found=""
  local base=""
  local base_lc=""
  while IFS= read -r found; do
    [ -n "$found" ] || continue
    base="$(basename -- "$found")"
    base_lc="$(printf '%s' "$base" | tr '[:upper:]' '[:lower:]')"
    case "$base_lc" in
      g09*|g04*|decisions*|proposals)
        die "Fuite AC05 détectée en mode --rex-blind (fichier ou répertoire exclu) : ${found}"
        ;;
    esac
    if [ -f "$found" ] && [[ "$base_lc" == *.csv ]]; then
      local header_line=""
      header_line="$(head -n 1 -- "$found" | tr -d '\r' | tr '[:upper:]' '[:lower:]')"
      local IFS_CSV_SAVED="$IFS"
      IFS=',;'
      local cols=()
      read -r -a cols <<< "$header_line"
      IFS="$IFS_CSV_SAVED"
      local col=""
      for col in "${cols[@]}"; do
        col="${col//\"/}"
        col="$(printf '%s' "$col" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
        case "$col" in
          avis|verdict|recommendation|recommandation|rank|rang|status_summary|"cad par succès net admissible"|"cad par succes net admissible")
            die "Fuite AC05 détectée en mode --rex-blind (colonne non neutre '${col}') dans ${found}"
            ;;
        esac
      done
    fi
  done < <(find "$scan_root" -mindepth 1 -print)
}

assert_no_symlinks_in_tree() {
  local root_path="$1"
  local label="$2"
  if [ -L "$root_path" ]; then
    die "Lien symbolique inattendu refusé (${label}) : ${root_path}"
  fi
  local symlinks=""
  if ! symlinks="$(find "$root_path" -type l -print)"; then
    die "Impossible d'analyser les liens symboliques dans ${label} (${root_path})."
  fi
  if [ -n "$symlinks" ]; then
    die "Lien(s) symbolique(s) inattendu(s) détecté(s) dans ${label} : ${symlinks}"
  fi
}

assert_no_forbidden_paths_in_tree() {
  local root_path="$1"
  local label="$2"
  local hits=""
  if ! hits="$(find "$root_path" \( -name 'evals' -o -name 'docs' -o -name '.git' -o -name 'oracles' \) -print)"; then
    die "Impossible de vérifier l'absence de répertoires interdits dans ${label} (${root_path})."
  fi
  if [ -n "$hits" ]; then
    die "Répertoire(s) ou fichier(s) interdit(s) détecté(s) dans ${label} : ${hits}"
  fi
}

copy_whitelisted_dir() {
  local src="$1"
  local dst="$2"
  local label="$3"
  if [ ! -d "$src" ] || [ -L "$src" ]; then
    die "Ressource obligatoire absente ou lien symbolique interdit (${label}) : ${src}"
  fi
  assert_no_symlinks_in_tree "$src" "$label"
  assert_no_forbidden_paths_in_tree "$src" "$label"
  if ! cp -R -P -- "$src" "$dst"; then
    die "Échec de copie de ${label} (${src} -> ${dst})."
  fi
}

copy_whitelisted_file() {
  local src="$1"
  local dst="$2"
  local label="$3"
  if [ ! -f "$src" ] || [ -L "$src" ]; then
    die "Fichier obligatoire absent ou lien symbolique interdit (${label}) : ${src}"
  fi
  if ! cp -P -- "$src" "$dst"; then
    die "Échec de copie du fichier ${label} (${src} -> ${dst})."
  fi
}

read_marker_field() {
  local marker_file="$1"
  local key="$2"
  local matches=()
  local line=""
  while IFS= read -r line || [ -n "$line" ]; do
    if [[ "$line" == "${key}="* ]]; then
      matches+=("${line#*=}")
    fi
  done < "$marker_file"
  [ "${#matches[@]}" -eq 1 ] || return 1
  [ -n "${matches[0]}" ] || return 1
  printf '%s\n' "${matches[0]}"
}

validate_mode_profile_pair() {
  local mode="$1"
  local profile="$2"
  local context="${3:-exécution}"
  case "$mode" in
    manual)
      if [ "$profile" != "synthetic-manual" ]; then
        die "Incohérence mode/profil (${context}) : le mode 'manual' exige exclusivement le profil 'synthetic-manual' (reçu : '${profile}')."
      fi
      ;;
    agentic)
      if [ "$profile" != "synthetic-agentic" ]; then
        die "Incohérence mode/profil (${context}) : le mode 'agentic' exige exclusivement le profil 'synthetic-agentic' (reçu : '${profile}')."
      fi
      ;;
    *)
      die "Mode non pris en charge (${context}) : '${mode}' (attendu : manual ou agentic)."
      ;;
  esac
}

verify_marker_identity() {
  local marker_file="$1"
  local expected_session="$2"
  local context="$3"

  if [ -z "$expected_session" ]; then
    die "Jeton de session attendu obligatoire et non vide (${context})."
  fi
  if [ ! -f "$marker_file" ] || [ -L "$marker_file" ]; then
    die "Marqueur d'isolation absent ou lien symbolique (${context}) : ${marker_file}"
  fi

  local actual_creator=""
  actual_creator="$(read_marker_field "$marker_file" "CREATED_BY")" \
    || die "Champ CREATED_BY absent ou dupliqué (${context}) dans ${marker_file}."
  if [ "$actual_creator" != "$SCRIPT_NAME" ]; then
    die "Marqueur non reconnu (${context}) : créé par '${actual_creator}' != '${SCRIPT_NAME}'."
  fi

  local actual_session=""
  actual_session="$(read_marker_field "$marker_file" "EVAL_SANDBOX_SESSION")" \
    || die "Champ EVAL_SANDBOX_SESSION absent ou dupliqué (${context}) dans ${marker_file}."
  if [ "$actual_session" != "$expected_session" ]; then
    die "Jeton de session incohérent (${context}) pour ${marker_file}."
  fi
}

safe_cleanup_dir() {
  local target_dir="$1"
  local expected_session="$2"
  local tmp_base_real="$3"
  local repo_root_real="$4"

  if [ -z "$target_dir" ] || [ "$target_dir" = "/" ] || [ "$target_dir" = "." ] || [ "$target_dir" = ".." ]; then
    die "Refus de nettoyage : chemin cible invalide (${target_dir})."
  fi
  if [ -n "${HOME:-}" ] && [ "$target_dir" = "$HOME" ]; then
    die "Refus de nettoyage : impossible de cibler HOME (${target_dir})."
  fi
  if [ -L "$target_dir" ]; then
    die "Refus de nettoyage : le chemin cible est un lien symbolique (${target_dir})."
  fi
  if [ ! -d "$target_dir" ]; then
    die "Refus de nettoyage : répertoire introuvable (${target_dir})."
  fi

  local target_real=""
  target_real="$(resolve_real_path "$target_dir")" || die "Refus de nettoyage : impossible de résoudre ${target_dir}."

  if [ "$target_real" = "/" ] || { [ -n "${HOME:-}" ] && [ "$target_real" = "$HOME" ]; }; then
    die "Refus de nettoyage : chemin système ou HOME interdit (${target_real})."
  fi
  if [ -n "$repo_root_real" ] && is_inside_or_equal "$target_real" "$repo_root_real"; then
    die "Refus de nettoyage : chemin situé dans le dépôt principal (${target_real})."
  fi

  local parent_real=""
  local base_name=""
  parent_real="$(dirname -- "$target_real")"
  base_name="$(basename -- "$target_real")"

  if [ "$parent_real" != "$tmp_base_real" ]; then
    die "Refus de nettoyage : ${target_real} n'est pas un enfant direct du répertoire temporaire autorisé (${tmp_base_real})."
  fi
  if ! is_valid_dir_basename "$base_name"; then
    die "Refus de nettoyage : préfixe de répertoire temporaire non reconnu (${base_name})."
  fi

  local marker_file="${target_real}/.eval-sandbox-marker"
  verify_marker_identity "$marker_file" "$expected_session" "nettoyage"

  # Never run chmod -R u+w on a tree containing symlinks.
  assert_no_symlinks_in_tree "$target_real" "nettoyage"

  if ! chmod -R u+w -- "$target_real"; then
    die "Échec de chmod -R u+w lors du nettoyage de ${target_real}."
  fi
  if ! rm -rf -- "$target_real"; then
    die "Échec de rm -rf lors du nettoyage de ${target_real}."
  fi
}

cleanup_on_exit() {
  local rc=$?
  if [ "$rc" -ne 0 ] && [ "$AUTO_CLEANUP_ON_FAILURE" = "true" ] && [ -n "$CREATED_EVAL_DIR" ] && [ -d "$CREATED_EVAL_DIR" ]; then
    cd -- "$ACTIVE_TMP_BASE_REAL" 2>/dev/null || cd / 2>/dev/null || true
    safe_cleanup_dir "$CREATED_EVAL_DIR" "$CREATED_SESSION_ID" "$ACTIVE_TMP_BASE_REAL" "$ACTIVE_REPO_ROOT_REAL" || true
  fi
  exit "$rc"
}

trap cleanup_on_exit EXIT

verify_workspace() {
  local eval_dir="$1"
  local mode="$2"
  local profile="$3"
  local include_aws="$4"
  local skills_csv="$5"
  local expected_session="$6"
  local tmp_base_real="$7"
  local repo_root_real="$8"

  validate_mode_profile_pair "$mode" "$profile" "vérification"
  if [ "$include_aws" != "true" ] && [ "$include_aws" != "false" ]; then
    die "Valeur INCLUDE_AWS invalide dans l'espace d'évaluation : '${include_aws}'."
  fi

  if [ -z "$eval_dir" ] || [ -L "$eval_dir" ] || [ ! -d "$eval_dir" ]; then
    die "Répertoire d'évaluation absent, invalide ou lien symbolique : ${eval_dir}"
  fi

  local eval_dir_real=""
  eval_dir_real="$(resolve_real_path "$eval_dir")" || die "Impossible de résoudre ${eval_dir}."

  if is_inside_or_equal "$eval_dir_real" "$repo_root_real"; then
    die "Isolation rompue : l'espace d'évaluation (${eval_dir_real}) est situé dans le dépôt principal (${repo_root_real})."
  fi
  if [ "$(dirname -- "$eval_dir_real")" != "$tmp_base_real" ]; then
    die "Isolation rompue : ${eval_dir_real} doit être créé directement sous ${tmp_base_real}."
  fi
  if ! is_valid_dir_basename "$(basename -- "$eval_dir_real")" "$mode"; then
    die "Isolation rompue : nom de répertoire temporaire incohérent avec le mode '${mode}' (${eval_dir_real})."
  fi

  local marker_file="${eval_dir_real}/.eval-sandbox-marker"
  verify_marker_identity "$marker_file" "$expected_session" "vérification"

  local marker_mode=""
  local marker_profile=""
  local marker_include_aws=""
  local marker_skills=""
  local marker_rex_blind="false"
  marker_mode="$(read_marker_field "$marker_file" "MODE")" || die "Champ MODE absent ou dupliqué dans ${marker_file}."
  marker_profile="$(read_marker_field "$marker_file" "PROFILE")" || die "Champ PROFILE absent ou dupliqué dans ${marker_file}."
  marker_include_aws="$(read_marker_field "$marker_file" "INCLUDE_AWS")" || die "Champ INCLUDE_AWS absent ou dupliqué dans ${marker_file}."
  marker_skills="$(read_marker_field "$marker_file" "SKILLS")" || die "Champ SKILLS absent ou dupliqué dans ${marker_file}."
  if grep -q '^REX_BLIND=' "$marker_file"; then
    marker_rex_blind="$(read_marker_field "$marker_file" "REX_BLIND")" || die "Champ REX_BLIND invalide ou dupliqué dans ${marker_file}."
  fi
  if [ "$marker_rex_blind" != "true" ] && [ "$marker_rex_blind" != "false" ]; then
    die "Valeur REX_BLIND invalide dans ${marker_file} : '${marker_rex_blind}'."
  fi
  validate_mode_profile_pair "$marker_mode" "$marker_profile" "marqueur"
  if [ "$marker_mode" != "$mode" ] || [ "$marker_profile" != "$profile" ] || [ "$marker_include_aws" != "$include_aws" ] || [ "$marker_skills" != "$skills_csv" ]; then
    die "Incohérence entre les métadonnées du marqueur (${marker_mode}/${marker_profile}/${marker_include_aws}/${marker_skills}) et le contexte attendu (${mode}/${profile}/${include_aws}/${skills_csv})."
  fi

  # Parse and validate every listed skill.
  local parsed_skills=()
  local IFS_SAVED="$IFS"
  IFS=','
  read -r -a parsed_skills <<< "$skills_csv"
  IFS="$IFS_SAVED"
  [ "${#parsed_skills[@]}" -ge 1 ] || die "Champ SKILLS vide dans ${marker_file}."
  local sk=""
  for sk in "${parsed_skills[@]}"; do
    validate_skill_name "$sk"
  done

  # Reject forbidden paths and any unexpected symbolic link anywhere in workspace.
  assert_no_forbidden_paths_in_tree "$eval_dir_real" "espace d'évaluation"
  assert_no_symlinks_in_tree "$eval_dir_real" "espace d'évaluation"

  # Verify all mandatory resources are present and readable regular files/directories
  # at the canonical workspace-root layout (identical across repo, manual, and agentic modes — REV-R14.3).
  local mandatory_files=(
    "${eval_dir_real}/framework/policies/adaptive-interaction-policy.md"
    "${eval_dir_real}/framework/policies/expert-discovery-policy.md"
    "${eval_dir_real}/framework/catalogs/enterprise-principles.yaml"
    "${eval_dir_real}/framework/catalogs/architecture-patterns/index.yaml"
    "${eval_dir_real}/framework/catalogs/risks-and-mitigations/index.yaml"
    "${eval_dir_real}/framework/catalogs/authorities/decision-rights.yaml"
    "${eval_dir_real}/framework/catalogs/evaluation-criteria/criteria.yaml"
    "${eval_dir_real}/framework/templates/G01_framing.md"
    "${eval_dir_real}/framework/templates/G08_comparison.csv"
    "${eval_dir_real}/framework/templates/G09_committee_note.md"
    "${eval_dir_real}/framework/templates/H01_handover.md"
    "${eval_dir_real}/profiles/examples/${profile}/profile.yaml"
    "${eval_dir_real}/profiles/examples/${profile}/authorities.csv"
  )

  local skill_root=""
  if [ "$mode" = "agentic" ]; then
    skill_root="${eval_dir_real}/.claude/skills"
  else
    skill_root="${eval_dir_real}/framework/skills"
  fi

  for sk in "${parsed_skills[@]}"; do
    mandatory_files+=("${skill_root}/${sk}/SKILL.md")
    if [ "$sk" = "frame-mandate" ]; then
      mandatory_files+=(
        "${skill_root}/frame-mandate/references/discovery-questioning-guide.md"
        "${skill_root}/frame-mandate/references/expert-prioritization-and-option-generation.md"
        "${skill_root}/frame-mandate/references/context-loading-and-catalog-routing.md"
        "${skill_root}/frame-mandate/references/evidence-and-framing-checklist.md"
        "${skill_root}/frame-mandate/assets/discovery-output-skeleton.md"
      )
      if [ "$mode" = "manual" ]; then
        mandatory_files+=("${eval_dir_real}/mandate/revisions/R1/G01_framing.md")
      fi
    elif [ "$sk" = "compare-options" ]; then
      mandatory_files+=(
        "${skill_root}/compare-options/references/catalog-routing-and-aws-governance.md"
        "${skill_root}/compare-options/references/option-design-and-comparison-guide.md"
        "${skill_root}/compare-options/references/g08-neutrality-and-evidence-checklist.md"
        "${skill_root}/compare-options/assets/comparison-dossier-skeleton.md"
      )
      if [ "$mode" = "manual" ]; then
        mandatory_files+=("${eval_dir_real}/mandate/revisions/R1/G08_comparison.csv")
      fi
    elif [ "$sk" = "challenge-and-recommend" ]; then
      mandatory_files+=(
        "${skill_root}/challenge-and-recommend/references/rex-blind-protocol-and-counter-examples.md"
        "${skill_root}/challenge-and-recommend/references/committee-note-g09-and-governance-checklist.md"
        "${skill_root}/challenge-and-recommend/assets/rex-counter-review-skeleton.md"
      )
      if [ "$mode" = "manual" ]; then
        if [ "$marker_rex_blind" = "true" ]; then
          mandatory_files+=("${eval_dir_real}/mandate/revisions/R1/REX_counter_review.md")
        else
          mandatory_files+=("${eval_dir_real}/mandate/revisions/R1/G09_committee_note.md")
        fi
      fi
    elif [ "$sk" = "handover-and-resume" ]; then
      mandatory_files+=(
        "${skill_root}/handover-and-resume/references/resume-rights-and-expiry-checklist.md"
        "${skill_root}/handover-and-resume/references/incident-containment-and-lessons-routing.md"
        "${skill_root}/handover-and-resume/assets/resume-verification-skeleton.md"
      )
      if [ "$mode" = "manual" ]; then
        mandatory_files+=("${eval_dir_real}/mandate/revisions/R1/H01_handover.md")
      fi
    fi
  done

  if [ "$marker_rex_blind" = "true" ]; then
    assert_rex_blind_clean "$eval_dir_real"
  fi

  if [ "$include_aws" = "true" ]; then
    mandatory_files+=(
      "${eval_dir_real}/providers/aws/manifest.json"
    )
  elif [ -e "${eval_dir_real}/providers/aws" ]; then
    die "Pack providers/aws présent sans activation explicite (--include-aws)."
  fi

  local f=""
  for f in "${mandatory_files[@]}"; do
    if [ ! -f "$f" ] || [ ! -r "$f" ] || [ -L "$f" ]; then
      die "Ressource obligatoire manquante ou illisible dans l'espace isolé : ${f}"
    fi
  done

  # Verify canonical relative shared-policy resolution from every projected SKILL.md and nested references/ (REV-R14.3, REV-R15).
  local policy_name=""
  local expected_policy=""
  local rel_policy=""
  local resolved_policy=""
  for sk in "${parsed_skills[@]}"; do
    for policy_name in adaptive-interaction-policy.md expert-discovery-policy.md; do
      expected_policy="${eval_dir_real}/framework/policies/${policy_name}"
      for rel_policy in \
          "${skill_root}/${sk}/../../../framework/policies/${policy_name}" \
          "${skill_root}/${sk}/references/../../../../framework/policies/${policy_name}"; do
        resolved_policy="$(resolve_real_path "$rel_policy")" \
          || die "Échec de résolution relative de la politique commune depuis ${sk} : ${rel_policy}"
        if [ "$resolved_policy" != "$expected_policy" ] || [ ! -f "$resolved_policy" ] || [ ! -r "$resolved_policy" ]; then
          die "Résolution incohérente de la politique commune (${rel_policy} -> ${resolved_policy}, attendu ${expected_policy})."
        fi
      done
    done
  done

  if [ ! -d "${eval_dir_real}/mandate/revisions/R1" ] || [ ! -d "${eval_dir_real}/mandate/inputs" ]; then
    die "Arborescence mandate/ incomplète dans ${eval_dir_real}."
  fi

  # Verify read-only permissions were actually applied on copied reference trees.
  local ro_dirs=(
    "${eval_dir_real}/framework"
    "${eval_dir_real}/profiles"
  )
  if [ "$include_aws" = "true" ]; then
    ro_dirs+=("${eval_dir_real}/providers")
  fi
  if [ "$mode" = "agentic" ]; then
    ro_dirs+=("${eval_dir_real}/.claude/skills")
  fi
  local ro_dir=""
  local writable_hits=""
  for ro_dir in "${ro_dirs[@]}"; do
    if ! writable_hits="$(find "$ro_dir" -perm /0222 -print)"; then
      die "Impossible de vérifier les permissions lecture seule sur ${ro_dir}."
    fi
    if [ -n "$writable_hits" ]; then
      die "Permissions d'écriture encore actives sur un répertoire devant être en lecture seule : ${writable_hits}"
    fi
  done
}

prepare_workspace() {
  local mode="$1"
  local profile="$2"
  local include_aws="$3"
  local rex_blind="$4"
  local skills_csv="$5"
  local repo_root_real="$6"
  local tmp_base_real="$7"
  shift 7
  local mandate_inputs=("$@")

  validate_mode_profile_pair "$mode" "$profile" "prepare"

  if [ ! -d "$tmp_base_real" ] || [ ! -w "$tmp_base_real" ]; then
    die "Répertoire temporaire parent inexistant ou non inscriptible : ${tmp_base_real}"
  fi
  if is_inside_or_equal "$tmp_base_real" "$repo_root_real"; then
    die "Le répertoire temporaire (${tmp_base_real}) ne doit jamais être situé dans le dépôt principal (${repo_root_real})."
  fi

  local session_id=""
  session_id="$(generate_session_id)" || die "Impossible de générer un jeton de session unique."

  local dir_prefix=""
  dir_prefix="$(compute_dir_prefix "$skills_csv")"

  local eval_dir=""
  if ! eval_dir="$(mktemp -d "${tmp_base_real}/${dir_prefix}-${mode}-XXXXXX")"; then
    die "Échec de mktemp -d sous ${tmp_base_real}."
  fi
  if [ -z "$eval_dir" ] || [ ! -d "$eval_dir" ] || [ -L "$eval_dir" ]; then
    die "mktemp -d n'a pas produit un répertoire temporaire valide : ${eval_dir}"
  fi

  CREATED_EVAL_DIR="$eval_dir"
  CREATED_SESSION_ID="$session_id"
  AUTO_CLEANUP_ON_FAILURE="true"

  local marker_file="${eval_dir}/.eval-sandbox-marker"
  if ! printf 'CREATED_BY=%s\nEVAL_SANDBOX_SESSION=%s\nMODE=%s\nPROFILE=%s\nINCLUDE_AWS=%s\nREX_BLIND=%s\nSKILLS=%s\n' \
      "$SCRIPT_NAME" "$session_id" "$mode" "$profile" "$include_aws" "$rex_blind" "$skills_csv" > "$marker_file"; then
    die "Impossible d'écrire le marqueur d'isolation ${marker_file}."
  fi

  # 1. Create whitelisted directory structure matching canonical workspace-root paths (REV-R14.3).
  if ! mkdir -p \
      "${eval_dir}/framework" \
      "${eval_dir}/profiles/examples" \
      "${eval_dir}/mandate/revisions/R1" \
      "${eval_dir}/mandate/inputs"; then
    die "Échec de création de l'arborescence de travail dans ${eval_dir}."
  fi

  local parsed_skills=()
  local IFS_SAVED="$IFS"
  IFS=','
  read -r -a parsed_skills <<< "$skills_csv"
  IFS="$IFS_SAVED"

  local skill_dest_root=""
  if [ "$mode" = "agentic" ]; then
    skill_dest_root="${eval_dir}/.claude/skills"
  else
    skill_dest_root="${eval_dir}/framework/skills"
  fi
  if ! mkdir -p "$skill_dest_root"; then
    die "Échec de création de ${skill_dest_root}."
  fi

  local sk=""
  for sk in "${parsed_skills[@]}"; do
    copy_whitelisted_dir \
      "${repo_root_real}/framework/skills/${sk}" \
      "${skill_dest_root}/${sk}" \
      "framework/skills/${sk}"
  done

  # 2. Copy shared policies, neutral catalogs, canonical templates, and selected synthetic profile only.
  copy_whitelisted_dir \
    "${repo_root_real}/framework/policies" \
    "${eval_dir}/framework/policies" \
    "framework/policies"
  copy_whitelisted_dir \
    "${repo_root_real}/framework/catalogs" \
    "${eval_dir}/framework/catalogs" \
    "framework/catalogs"
  copy_whitelisted_dir \
    "${repo_root_real}/framework/templates" \
    "${eval_dir}/framework/templates" \
    "framework/templates"
  copy_whitelisted_dir \
    "${repo_root_real}/profiles/examples/${profile}" \
    "${eval_dir}/profiles/examples/${profile}" \
    "profiles/examples/${profile}"

  # 3. Optional AWS pack ONLY when explicitly requested.
  if [ "$include_aws" = "true" ]; then
    if ! mkdir -p "${eval_dir}/providers"; then
      die "Échec de création de ${eval_dir}/providers."
    fi
    copy_whitelisted_dir \
      "${repo_root_real}/providers/aws" \
      "${eval_dir}/providers/aws" \
      "providers/aws"
  fi

  # 4. Copy optional synthetic mandate inputs (reject symlinks & forbidden directories).
  local input_path=""
  for input_path in "${mandate_inputs[@]}"; do
    [ -n "$input_path" ] || continue
    if [ -L "$input_path" ]; then
      die "Pièce d'entrée synthétique sous forme de lien symbolique refusée : ${input_path}"
    fi
    if [ -d "$input_path" ]; then
      copy_whitelisted_dir "$input_path" "${eval_dir}/mandate/inputs/$(basename -- "$input_path")" "mandate-input:${input_path}"
    elif [ -f "$input_path" ]; then
      copy_whitelisted_file "$input_path" "${eval_dir}/mandate/inputs/$(basename -- "$input_path")" "mandate-input:${input_path}"
    else
      die "Pièce d'entrée synthétique introuvable : ${input_path}"
    fi
  done

  if [ "$mode" = "manual" ]; then
    for sk in "${parsed_skills[@]}"; do
      if [ "$sk" = "frame-mandate" ]; then
        copy_whitelisted_file \
          "${eval_dir}/framework/templates/G01_framing.md" \
          "${eval_dir}/mandate/revisions/R1/G01_framing.md" \
          "mandate/revisions/R1/G01_framing.md"
      elif [ "$sk" = "compare-options" ]; then
        copy_whitelisted_file \
          "${eval_dir}/framework/templates/G08_comparison.csv" \
          "${eval_dir}/mandate/revisions/R1/G08_comparison.csv" \
          "mandate/revisions/R1/G08_comparison.csv"
      elif [ "$sk" = "challenge-and-recommend" ]; then
        if [ "$rex_blind" = "true" ]; then
          copy_whitelisted_file \
            "${eval_dir}/framework/skills/challenge-and-recommend/assets/rex-counter-review-skeleton.md" \
            "${eval_dir}/mandate/revisions/R1/REX_counter_review.md" \
            "mandate/revisions/R1/REX_counter_review.md"
        else
          copy_whitelisted_file \
            "${eval_dir}/framework/templates/G09_committee_note.md" \
            "${eval_dir}/mandate/revisions/R1/G09_committee_note.md" \
            "mandate/revisions/R1/G09_committee_note.md"
        fi
      elif [ "$sk" = "handover-and-resume" ]; then
        copy_whitelisted_file \
          "${eval_dir}/framework/templates/H01_handover.md" \
          "${eval_dir}/mandate/revisions/R1/H01_handover.md" \
          "mandate/revisions/R1/H01_handover.md"
      fi
    done
  fi

  # 5. Apply OS read-only permissions to copied reference & skill trees (Layer C4 accidental-write guard).
  local ro_targets=(
    "${eval_dir}/framework"
    "${eval_dir}/profiles"
  )
  if [ "$include_aws" = "true" ]; then
    ro_targets+=("${eval_dir}/providers")
  fi
  if [ "$mode" = "agentic" ]; then
    ro_targets+=("${eval_dir}/.claude/skills")
  fi
  if ! chmod -R a-w -- "${ro_targets[@]}"; then
    die "Échec de chmod -R a-w sur les répertoires de référence dans ${eval_dir}."
  fi

  # 6. Mandatory post-preparation verification BEFORE announcing success.
  verify_workspace "$eval_dir" "$mode" "$profile" "$include_aws" "$skills_csv" "$session_id" "$tmp_base_real" "$repo_root_real"
}

launch_claude_in_workspace() {
  local eval_dir="$1"
  local expected_session="$2"
  local claude_cmd="$3"
  local tmp_base_real="$4"
  local repo_root_real="$5"
  shift 5
  local claude_args=("$@")

  # Refuse any --add-dir flag passed to Claude.
  local arg=""
  for arg in "${claude_args[@]}"; do
    if [ "$arg" = "--add-dir" ] || [[ "$arg" == --add-dir=* ]]; then
      die "Drapeau --add-dir interdit lors d'une évaluation isolée (REV-R12 / REV-R12.1)."
    fi
  done

  if [ -z "$eval_dir" ] || [ -L "$eval_dir" ] || [ ! -d "$eval_dir" ]; then
    die "Impossible de lancer : répertoire d'évaluation absent, invalide ou lien symbolique (${eval_dir})."
  fi

  local expected_eval_dir=""
  expected_eval_dir="$(resolve_real_path "$eval_dir")" || die "Impossible de résoudre ${eval_dir}."

  # Explicitly handle cd failure BEFORE launching anything.
  if ! cd -- "$eval_dir"; then
    die "Échec de cd vers ${eval_dir} ; lancement de Claude annulé."
  fi

  local actual_pwd=""
  actual_pwd="$(pwd -P)" || die "Impossible de déterminer le répertoire d'exécution courant."
  if [ "$actual_pwd" != "$expected_eval_dir" ]; then
    die "Le répertoire d'exécution courant (${actual_pwd}) ne correspond pas à ${expected_eval_dir} ; lancement annulé."
  fi
  if is_inside_or_equal "$actual_pwd" "$repo_root_real"; then
    die "Refus d'exécuter Claude dans ou sous le dépôt principal (${repo_root_real})."
  fi

  local marker_file="${actual_pwd}/.eval-sandbox-marker"
  verify_marker_identity "$marker_file" "$expected_session" "lancement"

  local mode=""
  local profile=""
  local include_aws=""
  local skills_csv=""
  mode="$(read_marker_field "$marker_file" "MODE")" || die "Champ MODE manquant ou dupliqué dans ${marker_file}."
  profile="$(read_marker_field "$marker_file" "PROFILE")" || die "Champ PROFILE manquant ou dupliqué dans ${marker_file}."
  include_aws="$(read_marker_field "$marker_file" "INCLUDE_AWS")" || die "Champ INCLUDE_AWS manquant ou dupliqué dans ${marker_file}."
  skills_csv="$(read_marker_field "$marker_file" "SKILLS")" || die "Champ SKILLS manquant ou dupliqué dans ${marker_file}."

  validate_mode_profile_pair "$mode" "$profile" "marqueur avant lancement"
  if [ "$mode" != "agentic" ]; then
    die "Le lancement de Claude est réservé au mode agentic (mode actuel : ${mode})."
  fi

  # Re-verify all isolation invariants and mandatory resources immediately before launch.
  verify_workspace "$actual_pwd" "$mode" "$profile" "$include_aws" "$skills_csv" "$expected_session" "$tmp_base_real" "$repo_root_real"

  # Verify Claude executable exists and is executable before attempting launch.
  if [[ "$claude_cmd" == */* ]]; then
    if [ ! -x "$claude_cmd" ]; then
      die "Exécutable Claude introuvable ou non exécutable : ${claude_cmd}"
    fi
  else
    if ! command -v "$claude_cmd" >/dev/null 2>&1; then
      die "Commande Claude introuvable sur PATH : ${claude_cmd}"
    fi
  fi

  # Final execution-directory check immediately prior to invoking Claude.
  actual_pwd="$(pwd -P)" || die "Impossible de re-vérifier pwd -P avant lancement."
  if [ "$actual_pwd" != "$expected_eval_dir" ]; then
    die "Dérive du répertoire d'exécution avant lancement (${actual_pwd} != ${expected_eval_dir})."
  fi

  if [ "${#claude_args[@]}" -gt 0 ]; then
    "$claude_cmd" "${claude_args[@]}"
  else
    "$claude_cmd"
  fi
}

main() {
  if [ "$#" -lt 1 ]; then
    usage >&2
    exit 2
  fi

  local action="$1"
  shift

  if [ "$action" = "-h" ] || [ "$action" = "--help" ]; then
    usage
    exit 0
  fi

  local mode="agentic"
  local profile=""
  local repo_root="$DEFAULT_REPO_ROOT"
  local tmp_base="/tmp"
  local include_aws="false"
  local rex_blind="false"
  local eval_dir=""
  local expected_session=""
  local claude_cmd="claude"
  local keep_workspace="false"
  local selected_skills=()
  local mandate_inputs=()
  local claude_args=()

  while [ "$#" -gt 0 ]; do
    case "$1" in
      --skill)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --skill."
        selected_skills+=("$2")
        shift 2
        ;;
      --mode)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --mode."
        mode="$2"
        shift 2
        ;;
      --profile)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --profile."
        profile="$2"
        shift 2
        ;;
      --repo-root)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --repo-root."
        repo_root="$2"
        shift 2
        ;;
      --tmp-base)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --tmp-base."
        tmp_base="$2"
        shift 2
        ;;
      --include-aws)
        include_aws="true"
        shift
        ;;
      --rex-blind)
        rex_blind="true"
        shift
        ;;
      --mandate-input)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --mandate-input."
        mandate_inputs+=("$2")
        shift 2
        ;;
      --eval-dir)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --eval-dir."
        eval_dir="$2"
        shift 2
        ;;
      --expected-session)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --expected-session."
        expected_session="$2"
        shift 2
        ;;
      --claude-cmd)
        [ "$#" -ge 2 ] || die "Valeur manquante pour --claude-cmd."
        claude_cmd="$2"
        shift 2
        ;;
      --keep-workspace)
        keep_workspace="true"
        shift
        ;;
      --)
        shift
        claude_args=("$@")
        break
        ;;
      -h|--help)
        usage
        exit 0
        ;;
      *)
        die "Option inconnue : $1"
        ;;
    esac
  done

  if [ ! -d "$repo_root" ]; then
    die "Racine de dépôt introuvable : ${repo_root}"
  fi
  if [ ! -d "$tmp_base" ]; then
    die "Répertoire temporaire parent introuvable : ${tmp_base}"
  fi

  ACTIVE_REPO_ROOT_REAL="$(resolve_real_path "$repo_root")" || die "Impossible de résoudre --repo-root."
  ACTIVE_TMP_BASE_REAL="$(resolve_real_path "$tmp_base")" || die "Impossible de résoudre --tmp-base."

  if [ "${#selected_skills[@]}" -eq 0 ]; then
    selected_skills=("$COMPAT_DEFAULT_SKILL")
  fi

  local skills_csv=""
  if [ "$action" = "prepare" ] || [ "$action" = "run" ]; then
    skills_csv="$(normalize_skills_csv "${selected_skills[@]}")"
  fi

  case "$action" in
    prepare)
      if [ "$mode" != "manual" ] && [ "$mode" != "agentic" ]; then
        die "Mode non pris en charge : ${mode} (attendu : manual ou agentic)."
      fi
      if [ -z "$profile" ]; then
        if [ "$mode" = "manual" ]; then
          profile="synthetic-manual"
        else
          profile="synthetic-agentic"
        fi
      fi
      validate_mode_profile_pair "$mode" "$profile" "prepare"
      if [ "${#mandate_inputs[@]}" -gt 0 ]; then
        prepare_workspace "$mode" "$profile" "$include_aws" "$rex_blind" "$skills_csv" "$ACTIVE_REPO_ROOT_REAL" "$ACTIVE_TMP_BASE_REAL" "${mandate_inputs[@]}"
      else
        prepare_workspace "$mode" "$profile" "$include_aws" "$rex_blind" "$skills_csv" "$ACTIVE_REPO_ROOT_REAL" "$ACTIVE_TMP_BASE_REAL"
      fi
      AUTO_CLEANUP_ON_FAILURE="false"
      printf 'EVAL_DIR=%s\n' "$CREATED_EVAL_DIR"
      printf 'EVAL_SESSION=%s\n' "$CREATED_SESSION_ID"
      ;;
    launch)
      [ -n "$eval_dir" ] || die "Option --eval-dir obligatoire pour launch."
      [ -n "$expected_session" ] || die "Option --expected-session obligatoire et non vide pour launch."
      if [ "${#claude_args[@]}" -gt 0 ]; then
        launch_claude_in_workspace "$eval_dir" "$expected_session" "$claude_cmd" "$ACTIVE_TMP_BASE_REAL" "$ACTIVE_REPO_ROOT_REAL" "${claude_args[@]}"
      else
        launch_claude_in_workspace "$eval_dir" "$expected_session" "$claude_cmd" "$ACTIVE_TMP_BASE_REAL" "$ACTIVE_REPO_ROOT_REAL"
      fi
      ;;
    run)
      if [ "$mode" != "agentic" ]; then
        die "La sous-commande run est réservée au mode agentic (utiliser prepare --mode manual pour le parcours manuel)."
      fi
      if [ -z "$profile" ]; then
        profile="synthetic-agentic"
      fi
      validate_mode_profile_pair "$mode" "$profile" "run"
      if [ "${#mandate_inputs[@]}" -gt 0 ]; then
        prepare_workspace "$mode" "$profile" "$include_aws" "$rex_blind" "$skills_csv" "$ACTIVE_REPO_ROOT_REAL" "$ACTIVE_TMP_BASE_REAL" "${mandate_inputs[@]}"
      else
        prepare_workspace "$mode" "$profile" "$include_aws" "$rex_blind" "$skills_csv" "$ACTIVE_REPO_ROOT_REAL" "$ACTIVE_TMP_BASE_REAL"
      fi
      local launch_rc=0
      if [ "${#claude_args[@]}" -gt 0 ]; then
        launch_claude_in_workspace "$CREATED_EVAL_DIR" "$CREATED_SESSION_ID" "$claude_cmd" "$ACTIVE_TMP_BASE_REAL" "$ACTIVE_REPO_ROOT_REAL" "${claude_args[@]}" || launch_rc=$?
      else
        launch_claude_in_workspace "$CREATED_EVAL_DIR" "$CREATED_SESSION_ID" "$claude_cmd" "$ACTIVE_TMP_BASE_REAL" "$ACTIVE_REPO_ROOT_REAL" || launch_rc=$?
      fi
      if [ "$keep_workspace" = "true" ]; then
        AUTO_CLEANUP_ON_FAILURE="false"
        printf 'WORKSPACE_KEPT=%s\n' "$CREATED_EVAL_DIR"
        printf 'CLEANUP_CMD=%s cleanup --eval-dir %q --expected-session %q --tmp-base %q\n' \
          "${SCRIPT_DIR}/${SCRIPT_NAME}" "$CREATED_EVAL_DIR" "$CREATED_SESSION_ID" "$ACTIVE_TMP_BASE_REAL"
      else
        AUTO_CLEANUP_ON_FAILURE="false"
        cd -- "$ACTIVE_TMP_BASE_REAL" || cd / || true
        safe_cleanup_dir "$CREATED_EVAL_DIR" "$CREATED_SESSION_ID" "$ACTIVE_TMP_BASE_REAL" "$ACTIVE_REPO_ROOT_REAL"
      fi
      exit "$launch_rc"
      ;;
    cleanup)
      [ -n "$eval_dir" ] || die "Option --eval-dir obligatoire pour cleanup."
      [ -n "$expected_session" ] || die "Option --expected-session obligatoire et non vide pour cleanup."
      safe_cleanup_dir "$eval_dir" "$expected_session" "$ACTIVE_TMP_BASE_REAL" "$ACTIVE_REPO_ROOT_REAL"
      printf 'CLEANED_EVAL_DIR=%s\n' "$eval_dir"
      ;;
    *)
      die "Sous-commande inconnue : ${action} (attendu : prepare, launch, run ou cleanup)."
      ;;
  esac
}

main "$@"
