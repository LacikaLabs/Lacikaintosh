# XNU kernel integration

**Status: SOURCE INFRASTRUCTURE STARTED — no Lacikaintosh kernel has been built or booted.**

## Source model

Lacikaintosh follows the useful separation used by HakiOS without copying its implementation:

| Path | Purpose |
| --- | --- |
| UPSTREAM | Exact public Apple XNU URL, release tag and commit SHA. |
| overlay/ | Lacikaintosh-owned files placed at their corresponding paths in the XNU tree. |
| patches/ | Reviewed changes to existing upstream files. |
| patches/series | Ordered list of patches to apply. |
| lib.sh | Shared validation and path helpers. |
| assemble.sh | Fetches and verifies pinned source, copies the overlay and applies patches in order. |
| export.sh | Exports local source changes to the overlay and patch series, with conservative limits. |
| import-patch.sh | Validates and registers one patch against an assembled source tree. |
| verify.sh | Fetches and assembles pinned XNU, then checks source/patch integrity. |
| roundtrip.sh | Runs isolated Git-fixture tests for patch import, export and reassembly. |

The initial baseline is XNU xnu-12377.121.6, pinned to commit
ac9718fb1af618d5ce8678d0dc6e8a58f252216f. The annotated Apple tag was checked
and its target commit matches this pin. This is not a claim that HANOIP is
supported, and it does not establish iOS 27 compatibility.

## Commands

Offline metadata and source-workflow checks:

    make check

Run isolated patch import/export round-trip tests (no XNU download required):

    make kernel-roundtrip

Fetch and assemble the exact upstream source (network required):

    make kernel-verify

Inspect compiler, linker, SDK and ARM64 capabilities:

    make toolchain-report

Import a reviewed patch against an assembled tree:

    bash kernel/import-patch.sh 0001-topic-name.patch ../xnu-lacikaintosh

Export local changes from a cleanly assembled tree:

    bash kernel/export.sh ../xnu-lacikaintosh

The import command validates a patch against the supplied tree and appends it
to the ordered series; it does not modify that source tree. Reassemble into a
fresh destination after changing the series.

The initial export command is intentionally conservative: it exports
untracked files into overlay and tracked modifications into a patch. It
currently requires an empty patch series to avoid duplicating patches that
have already been applied. It refuses upstream file deletions. The automated
tests verify this guard, successful import/export, invalid and duplicate
patch rejection, and export-then-reassemble content preservation.

## Toolchain detection

tools/detect-toolchain.py reports host tools, their discovered versions,
Clang's advertised targets, and common SDK locations. It does not install
anything, download an SDK, or claim that a complete XNU build environment is
available. kernel_build_ready deliberately remains false until a documented
build configuration and an actual reproducible compile/link test exist.

## Current limits

- The patch series is intentionally empty.
- The overlay contains no HANOIP kernel implementation yet.
- There is not yet a reproducible XNU build script or verified target config.
- Assembly and round-trip tests do not compile, link, boot, or test a kernel.
- No firmware, proprietary binaries, private keys, credentials or signing
  material are downloaded or stored.

The next engineering task after this infrastructure is a minimal, evidence-
backed Lacikaintosh-owned XNU source addition and its first real compile check.
