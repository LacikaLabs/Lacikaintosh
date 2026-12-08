# XNU kernel integration

**Status: SOURCE INFRASTRUCTURE STARTED — no Lacikaintosh kernel has been built or booted.**

## Source model

Lacikaintosh follows the useful separation used by HakiOS without copying its
implementation:

| Path | Purpose |
| --- | --- |
| UPSTREAM | Exact public Apple XNU URL, release tag and commit SHA. |
| overlay/ | Lacikaintosh-owned files placed at their corresponding paths in the XNU tree. |
| patches/ | Reviewed changes to existing upstream files. |
| patches/series | Ordered list of patches to apply. |
| lib.sh | Shared validation and path helpers. |
| assemble.sh | Fetches and verifies the pinned source, copies the overlay and applies the patch series. |
| export.sh | Exports local source changes to the overlay and patch series, with conservative limits. |
| import-patch.sh | Validates and registers one patch against an assembled source tree. |
| verify.sh | Repeats assembly in a temporary directory and checks source/patch integrity. |

The initial baseline is XNU xnu-12377.121.6, pinned to commit
ac9718fb1af618d5ce8678d0dc6e8a58f252216f. The annotated Apple tag was checked
and its target commit matches this pin. This is a public source baseline also
used in the HakiOS tree audit. It is not a claim that HANOIP is supported, and
it does not establish iOS 27 compatibility.

## Commands

Offline metadata validation:

    make check-kernel-metadata

Fetch and assemble the exact upstream source:

    bash kernel/assemble.sh ../xnu-lacikaintosh

Verify that the pinned source and patch series assemble:

    bash kernel/verify.sh

Import a reviewed patch against an assembled tree:

    bash kernel/import-patch.sh 0001-topic-name.patch ../xnu-lacikaintosh

Export local changes from an assembled tree:

    bash kernel/export.sh ../xnu-lacikaintosh

The import command checks the patch against the supplied tree and appends it
to the ordered series; it does not modify that tree. Reassemble into a fresh
destination after changing the series.

The initial export command is intentionally conservative: it exports
untracked files into overlay and tracked modifications into a patch. It
currently requires an empty patch series to avoid duplicating patches that
have already been applied. It refuses upstream file deletions. Review all
generated files before committing them.

Network commands accept --from REPOSITORY_URL to use a local clone or mirror
containing the same tag. The assemble destination must not already exist.

## Current limits

- The patch series is intentionally empty.
- The overlay contains no kernel implementation yet.
- There is not yet a build script: the exact external toolchain, SDK inputs and
  ARM64 platform configuration must be established before a build command can
  be called reproducible.
- Assembly and verification do not compile, link, boot, or test a kernel.
- No firmware, proprietary binaries, private keys, credentials or signing
  material are downloaded or stored.

Next tasks are patch round-trip tests, a toolchain capability report, and then
the first minimal Lacikaintosh-owned XNU source addition.
