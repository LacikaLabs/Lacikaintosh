# XNU kernel integration

**Status: first Lacikaintosh-owned ARM64 helper added; XNU has not been built or booted.**

## Source model

Lacikaintosh keeps its own files in `overlay/` and changes to existing Apple
files in ordered patches. The upstream pin is XNU xnu-12377.121.6 at
`ac9718fb1af618d5ce8678d0dc6e8a58f252216f`.

## First owned source contribution

- `overlay/osfmk/arm64/lacika_platform.h`
- `overlay/osfmk/arm64/lacika_platform.c`
- `patches/0001-lacika-platform-descriptor.patch`

The helper validates a versioned, bounded platform descriptor and rejects
unknown flags and malformed names. It performs no register access, memory-map
setup, interrupt configuration, device probing, or hardware initialization.
It is a small kernel-side contract for later platform packages, not HANOIP
support by itself.

The patch registers the source in `osfmk/conf/files.arm64` and exports the
header through the ARM64 Makefile. The native host test checks the validator's
input and error cases. A host test is not a substitute for compiling the
complete XNU kernel with Apple's build environment.

## Commands

- `make check` — offline checks, including native C tests.
- `make kernel-roundtrip` — isolated Git-fixture patch workflow tests.
- `make kernel-verify` — fetch and assemble pinned XNU (network required).
- `make toolchain-report` — inventory available compiler/linker/SDK tools.

## Current limits

- No reproducible XNU kernel build or link has been completed.
- No kernel has been booted in an emulator or on HANOIP.
- The descriptor is not yet called by an XNU platform startup path.
- HANOIP-specific CPU, interrupt, timer, memory, and peripheral integration
  belongs to the next platform phase and requires verified hardware evidence.
- Bluetooth remains intentionally out of scope for the planned HANOIP port.
- No firmware, proprietary binaries, private keys, credentials or signing
  material are included.
