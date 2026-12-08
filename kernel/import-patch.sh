#!/usr/bin/env bash
set -euo pipefail
source "$(dirname -- "\${BASH_SOURCE[0]}")/lib.sh"
usage() {
  cat <<'USAGE'
Usage: bash kernel/import-patch.sh PATCH_FILE ASSEMBLED_XNU_TREE
Validates a patch against an assembled tree, copies it into kernel/patches,
and appends it to kernel/patches/series. The source tree is not modified.
USAGE
}
[[ $# -eq 2 ]] || { usage >&2; exit 2; }
patch_file="$(cd -- "$(dirname -- "$1")" && pwd)/$(basename -- "$1")"
tree="$(cd -- "$2" && pwd)"
[[ -f "$patch_file" && ! -L "$patch_file" ]] || die "patch file not found or is a symlink"
[[ -d "$tree/.git" ]] || die "assembled source tree must be a Git checkout"
name="$(basename -- "$patch_file")"
[[ "$name" =~ ^[0-9]{4}-[a-z0-9][a-z0-9._-]*\.patch$ ]] || die "patch filename must look like 0001-topic-name.patch"
[[ ! -e "$KERNEL_DIR/patches/$name" ]] || die "patch already exists: $name"
marker="$tree/.git/lacikaintosh-upstream"
[[ -f "$marker" && "$(cat "$marker")" == "$UPSTREAM_TAG $UPSTREAM_COMMIT" ]] || die "source tree does not match pinned XNU baseline"
require_tool git
git -C "$tree" apply --stat "$patch_file" >/dev/null || die "file is not a valid Git patch"
git -C "$tree" apply --check "$patch_file" || die "patch does not apply cleanly to assembled source tree"
cp -- "$patch_file" "$KERNEL_DIR/patches/$name"
printf '%s\n' "$name" >> "$KERNEL_DIR/patches/series"
log "imported kernel/patches/$name"
log "source tree was not modified; re-run kernel-verify after reviewing the series"
