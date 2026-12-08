# Contributing to Lacikaintosh

Thanks for helping with Lacikaintosh, an experimental open-source research and
development project targeting the Motorola Moto G60 (HANOIP).

The project is not currently a bootable iOS port. Contributions must describe
what is implemented, what was tested, and what remains unknown.

## Before contributing

1. Read docs/ARCHITECTURE.md, docs/STATUS.md, and kernel/README.md.
2. Keep changes focused and explain the hardware or source evidence behind them.
3. Do not label code as working on HANOIP unless it has been tested on the
   physical Moto G60 and the test procedure and result are recorded.
4. Prefer small, reviewable commits and include tests for new behavior.

## XNU source, overlays, and patches

- kernel/UPSTREAM pins the public Apple XNU source URL, tag, and commit.
- New Lacikaintosh-owned files that belong in the XNU tree go under
  kernel/overlay/, using the same relative path they should have upstream.
- Changes to existing upstream files belong in kernel/patches/.
- kernel/patches/series is the authoritative application order.
- Preserve upstream copyright and license notices. Do not remove attribution.
- Keep project-authored changes identifiable and document their provenance.
  Review Apple's APSL terms before redistributing modified XNU.

For a new patch, assemble the pinned tree, create and review a unified Git
patch against that tree, then validate/import it:

    bash kernel/assemble.sh ../xnu-lacikaintosh
    bash kernel/import-patch.sh 0001-topic-name.patch ../xnu-lacikaintosh
    bash kernel/verify.sh

The import command checks that the patch applies to the supplied assembled
tree and records it in the ordered series. It does not modify that source tree.
Reassemble into a fresh destination after changing the series.

The initial kernel/export.sh workflow is deliberately conservative: it
exports untracked files to the overlay and tracked modifications to a patch,
but currently requires an empty patch series. It refuses to export deletions.
Review every generated file before committing it.

## Validation

Run offline checks before submitting:

    make check

When network access is available, also run:

    make kernel-verify

A successful source-assembly check is not a kernel compilation, link, boot, or
physical-device test. State exactly which checks were run.

## Hardware evidence and status labels

Use explicit status labels such as NOT_IMPLEMENTED, RESEARCH,
EXPERIMENTAL, and TESTED_ON_HANOIP. Include device model, software build,
test steps, logs, and known limitations for hardware claims. Do not infer
support from a device-tree entry alone.

Bluetooth is intentionally out of scope and must remain unsupported/disabled.

## What must not be committed

Do not commit Apple IPSW files, firmware images, proprietary vendor binaries,
private keys, signing material, passwords, API tokens, account credentials,
or personal data. Do not add generated build outputs unless a documented
reproducible test specifically requires a small fixture.

## Pull requests

A useful pull request includes a concise explanation, source references or
hardware evidence, tests and exact commands run, known limitations, and
license/attribution notes where upstream code is involved.
