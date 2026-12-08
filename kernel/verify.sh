#!/usr/bin/env bash
# Verify that the pinned source can be assembled and all listed patches apply.
# This is a source-integrity check, not a kernel build or boot test.
set -euo pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/lib.sh"

from="$UPSTREAM_URL"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --from) [[ $# -ge 2 ]] || die "--from requires a repository"; from="$2"; shift 2 ;;
    -h|--help)
      echo "Usage: bash kernel/verify.sh [--from REPOSITORY_URL]"
      exit 0
      ;;
    *) die "unknown argument: $1" ;;
  esac
done

require_tool mktemp
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
"$KERNEL_DIR/assemble.sh" --from "$from" "$work/xnu"
marker="$work/xnu/.git/lacikaintosh-upstream"
[[ -f "$marker" ]] || die "assembled tree is missing its upstream marker"
expected="$UPSTREAM_TAG $UPSTREAM_COMMIT"
actual="$(cat "$marker")"
[[ "$actual" == "$expected" ]] || die "upstream marker mismatch: $actual"
git -C "$work/xnu" diff --check
log "PASS: pinned source fetched, commit verified, overlay copied, patch series applied"
log "No compiler, kernel link, device boot, or hardware test was performed"
