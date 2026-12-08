# XNU kernel integration

**Status: Lacikaintosh-owned ARM64 platform metadata is now registered in the pinned XNU source build description. XNU has not yet been compiled or booted.**

## Source model

Lacikaintosh keeps its own files in `overlay/` and changes to existing Apple
files in ordered patches. The upstream pin is XNU xnu-12377.121.6 at
`ac9718fb1af618d5ce8678d0dc6e8a58f252216f`.

## ARM64 platform code

- `overlay/osfmk/arm64/lacika_platform.h`
- `overlay/osfmk/arm64/lacika_platform.c`
- `overlay/osfmk/arm64/lacika_hanoip_platform.h`
- `overlay/osfmk/arm64/lacika_hanoip_platform.c`
- `patches/0001-lacika-platform-descriptor.patch`
- `patches/0002-hanoip-platform-metadata.patch`

The generic helper validates a versioned, bounded platform descriptor. The
HANOIP module describes reference SDMMAGPIE metadata from the pinned public
device-tree analysis: MSM ID 365, GIC/PDC address constants, architectural
timer declaration and CPU topology. Its validator rejects inconsistent
metadata. It performs no register access, memory discovery, interrupt setup,
device probing or hardware initialization.

Patch 0002 registers the HANOIP source in `osfmk/conf/files.arm64` and exports
its header through the ARM64 Makefile. The native host test checks valid and
invalid metadata cases. The patch was checked against the expected post-0001
XNU file contexts. A host test is not a substitute for compiling the complete
XNU kernel with Apple's build environment.

## Commands

- `make check` — offline checks, including native C tests.
- `make kernel-roundtrip` — isolated Git-fixture patch workflow tests.
- `make kernel-verify` — fetch and assemble pinned XNU (network required).
- `make toolchain-report` — inventory available compiler/linker/SDK tools.

## Current limits

- No reproducible XNU kernel build or link has been completed.
- No kernel has been booted in an emulator or on HANOIP.
- The platform metadata is not yet called by an XNU platform startup path.
- HANOIP CPU, interrupt, timer, memory and peripheral initialization still
  require integration and verification against the actual boot environment.
- The physical handset's selected EVT1/DVT1/DVT2 overlay remains unresolved;
  `dtbo_idx=1` and active slot `_b` do not identify the board variant by
  themselves.
- Bluetooth remains intentionally out of scope for the planned HANOIP port.
- No firmware, proprietary binaries, private keys, credentials or signing
  material are included.
