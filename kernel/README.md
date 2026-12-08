# XNU kernel integration

**Status: NOT STARTED — no XNU source is vendored in this repository.**

Proposed separation:
- `upstream/`: source checkout location or documented source reference; do not commit a second unreviewed source dump.
- `patches/`: Lacikaintosh-authored, reviewable patch series with provenance and license notices.
- `overlay/`: project-owned additions kept separate from upstream files.
- `scripts/`: deterministic apply, export and verification tooling.
- `tests/`: host-side checks and regression tests.

First select and pin an exact upstream XNU revision, verify its license, toolchain and ARM64 target, then document the delta required for this platform. Do not describe a config template as a kernel build system.
