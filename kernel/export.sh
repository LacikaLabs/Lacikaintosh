#!/usr/bin/env bash
set -euo pipefail
source "$(dirname -- "\${BASH_SOURCE[0]}")/lib.sh"
usage() {
  cat <<'USAGE'
Usage: bash kernel/export.sh ASSEMBLED_XNU_TREE
Exports untracked files to kernel/overlay and tracked modifications to a patch.
Requires an empty patch series to prevent duplicating already-applied patches.
USAGE
}
[[ $# -eq 1 ]] || { usage >&2; exit 2; }
tree="$(cd -- "$1" && pwd)"
require_tool git; require_tool cp; require_tool cmp; require_tool mkdir
[[ -d "$tree/.git" ]] || die "source tree must be a Git checkout"
head="$(git -C "$tree" rev-parse HEAD)"
[[ "$head" == "$UPSTREAM_COMMIT" ]] || die "source HEAD does not match pinned XNU commit"
marker="$tree/.git/lacikaintosh-upstream"
[[ -f "$marker" && "$(cat "$marker")" == "$UPSTREAM_TAG $UPSTREAM_COMMIT" ]] || die "missing or mismatched upstream marker"
existing="$(series_patches)"
[[ -z "$existing" ]] || die "export currently requires an empty patch series"
while IFS= read -r -d '' deleted; do
  die "deleted upstream file requires manual review: $deleted"
done < <(git -C "$tree" diff --name-only --diff-filter=D -z HEAD)
while IFS= read -r -d '' file; do
  [[ -f "$tree/$file" && ! -L "$tree/$file" ]] || die "untracked path is not a regular file: $file"
  target="$KERNEL_DIR/overlay/$file"
  mkdir -p -- "$(dirname -- "$target")"
  if [[ -e "$target" && ( ! -f "$target" || -L "$target" ) ]]; then
    die "overlay destination is not a regular file: $target"
  fi
  if [[ ! -e "$target" ]] || ! cmp -s -- "$tree/$file" "$target"; then
    cp -- "$tree/$file" "$target"
    log "exported overlay: $file"
  fi
done < <(git -C "$tree" ls-files --others --exclude-standard -z)
patch_tmp="$(mktemp "$KERNEL_DIR/patches/.export.XXXXXX")"
cleanup() { rm -f -- "$patch_tmp"; }
trap cleanup EXIT
git -C "$tree" diff --binary --no-ext-diff --no-renames HEAD -- > "$patch_tmp"
if [[ -s "$patch_tmp" ]]; then
  count=0
  while IFS= read -r entry; do
    entry="\${entry%%#*}"
    entry="$(printf '%s' "$entry" | tr -d '[:space:]')"
    [[ -z "$entry" ]] || count=$((count + 1))
  done < "$KERNEL_DIR/patches/series"
  name="$(printf '%04d-exported-local-changes.patch' "$((count + 1))")"
  destination="$KERNEL_DIR/patches/$name"
  [[ ! -e "$destination" ]] || die "patch already exists: $destination"
  mv -- "$patch_tmp" "$destination"
  printf '%s\n' "$name" >> "$KERNEL_DIR/patches/series"
  log "exported tracked changes as kernel/patches/$name"
else
  log "no tracked upstream modifications to export"
fi
log "export complete; review all generated files before committing"
