#!/usr/bin/env bash
# Shared helpers for Lacikaintosh's pinned XNU source workflow.
set -euo pipefail

KERNEL_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd -- "$KERNEL_DIR/.." && pwd)"

# UPSTREAM is a project-maintained shell assignment file.
# shellcheck source=UPSTREAM
. "$KERNEL_DIR/UPSTREAM"

die() { printf 'lacikaintosh-kernel: error: %s\n' "$*" >&2; exit 1; }
log() { printf 'lacikaintosh-kernel: %s\n' "$*"; }

[[ "$UPSTREAM_URL" == https://github.com/apple-oss-distributions/xnu.git ]] ||
  die "unexpected upstream URL in kernel/UPSTREAM"
[[ "$UPSTREAM_TAG" =~ ^xnu-[A-Za-z0-9._-]+$ ]] ||
  die "invalid XNU tag in kernel/UPSTREAM"
[[ "$UPSTREAM_COMMIT" =~ ^[0-9a-f]{40}$ ]] ||
  die "UPSTREAM_COMMIT must be a full 40-character lowercase commit SHA"

require_tool() {
  command -v "$1" >/dev/null 2>&1 || die "required tool not found: $1"
}

series_patches() {
  local entry
  while IFS= read -r entry || [[ -n "$entry" ]]; do
    entry="${entry%%#*}"
    entry="$(printf '%s' "$entry" | tr -d '[:space:]')"
    [[ -z "$entry" ]] && continue
    [[ "$entry" != /* && "$entry" != *".."* ]] ||
      die "unsafe patch path in kernel/patches/series: $entry"
    [[ -f "$KERNEL_DIR/patches/$entry" ]] ||
      die "patch listed in series does not exist: $entry"
    printf '%s\n' "$KERNEL_DIR/patches/$entry"
  done < "$KERNEL_DIR/patches/series"
}
