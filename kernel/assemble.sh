#!/usr/bin/env bash
# Assemble pinned Apple XNU + Lacikaintosh overlay + ordered patch series.
set -euo pipefail
# shellcheck source=lib.sh
source "$(dirname -- "${BASH_SOURCE[0]}")/lib.sh"

usage() {
  cat <<'USAGE'
Usage: kernel/assemble.sh [--from REPOSITORY_URL] DESTINATION

Fetch the exact pinned XNU tag, verify its commit, copy the project overlay,
and apply kernel/patches/series in order. DESTINATION must not already exist.
--from permits an existing mirror or local Git repository with the same tag.
USAGE
}

from="$UPSTREAM_URL"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --from) [[ $# -ge 2 ]] || die "--from requires a repository"; from="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    -*) die "unknown option: $1" ;;
    *) break ;;
  esac
done
[[ $# -eq 1 ]] || { usage >&2; exit 2; }
dest="$1"
[[ ! -e "$dest" ]] || die "destination already exists: $dest"

require_tool git
require_tool cp
require_tool find
require_tool sort

parent="$(dirname -- "$dest")"
mkdir -p "$parent"
tmp="$(mktemp -d "${parent%/}/.lacikaintosh-xnu.XXXXXX")"
cleanup() { rm -rf -- "$tmp"; }
trap cleanup EXIT

log "fetching $UPSTREAM_TAG"
git -C "$tmp" init -q
git -C "$tmp" fetch --quiet --depth 1 "$from" "refs/tags/$UPSTREAM_TAG"
actual="$(git -C "$tmp" rev-parse 'FETCH_HEAD^{commit}')"
[[ "$actual" == "$UPSTREAM_COMMIT" ]] ||
  die "$UPSTREAM_TAG resolved to $actual, expected $UPSTREAM_COMMIT"

git -C "$tmp" checkout --quiet --detach "$actual"

# Copy project-owned additions into their corresponding XNU tree paths.
while IFS= read -r -d '' file; do
  rel="${file#"$KERNEL_DIR/overlay/"}"
  [[ "$rel" != *"/../"* && "$rel" != ../* ]] || die "unsafe overlay path: $rel"
  mkdir -p "$tmp/$(dirname -- "$rel")"
  cp -p -- "$file" "$tmp/$rel"
done < <(find "$KERNEL_DIR/overlay" -type f ! -name .gitkeep -print0 | sort -z)

# Apply only explicitly listed patches, in their declared order.
while IFS= read -r patch; do
  log "applying ${patch#"$KERNEL_DIR/"}"
  git -C "$tmp" apply --check "$patch"
  git -C "$tmp" apply "$patch"
done < <(series_patches)

git -C "$tmp" diff --check
printf '%s\n' "$UPSTREAM_TAG $UPSTREAM_COMMIT" > "$tmp/.git/lacikaintosh-upstream"
mv -- "$tmp" "$dest"
trap - EXIT
log "assembled source tree at $dest"
log "this validates source assembly only; it does not compile or boot XNU"
