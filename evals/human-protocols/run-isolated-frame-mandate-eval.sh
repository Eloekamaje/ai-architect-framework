#!/usr/bin/env bash
# Backward-compatible wrapper for isolated frame-mandate evaluation (REV-R12.1 / REV-R14.3).
# Delegates all fail-closed isolation logic to the single shared source of truth:
# `evals/human-protocols/run-isolated-skill-eval.sh`.

set -euo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
export EVAL_COMPAT_CREATOR="run-isolated-frame-mandate-eval.sh"
export EVAL_COMPAT_DIR_PREFIX="eval-frame-mandate"
export EVAL_COMPAT_DEFAULT_SKILL="frame-mandate"

exec "${SCRIPT_DIR}/run-isolated-skill-eval.sh" "$@"
