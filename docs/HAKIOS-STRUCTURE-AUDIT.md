# HakiOS structure audit and Lacikaintosh adaptation

## Source inspected

- Repository: https://github.com/oosexgang/hakios-xnu-kernel
- Branch: `common`
- Commit inspected: `e72c3edd61e1fde30a1588fabdfb6c00b97b861e`
- Tree entries inspected: 1,662
- Key references: `README.md`, `Makefile`, `Documentation/layout.md`, `Documentation/architecture.md`, `Documentation/building.md`, `Documentation/porting.md`, `kernel/README.md`, `CONTRIBUTING.md`, and `MAINTAINERS`.

This is a structural review, not a copy of HakiOS source. Lacikaintosh must implement and validate its own code. Reuse of external code requires checking the exact license, provenance, and compatibility first.

## What HakiOS's current `common` branch contains

The repository has a Linux/Android-kernel-style layout. Its major areas are:

| HakiOS path | Purpose observed in the repository |
|---|---|
| `arch/arm64/boot/` | UEFI loader, payload/image packers, identity tooling, boot source, and device-tree board descriptions |
| `arch/arm64/boot/dts/` | Board packages; a board has `board.dts`, `soc.dtsi`, and documentation |
| `arch/arm64/kernel/` | ARM64-specific kernel support such as PSCI/SMP, GIC, CPU support, and return-to-loader code |
| `arch/arm64/include/` | Architecture-specific headers |
| `arch/arm64/configs/` | Defconfigs and Kconfig fragments for phone, QEMU, and bring-up |
| `kernel/` | Pinned upstream XNU reference, patch series, overlay, assembly/export/build/verification scripts, dependencies, and Linux compatibility layer |
| `drivers/board/` | Hardware-facing drivers grouped by functional subsystem |
| `drivers/iokit/` | IOKit-facing compatibility/stand-in implementations |
| `include/board/` | Headers shared by kernel and user-space tools |
| `fs/apfs/`, `fs/ramfs/` | Filesystem implementations |
| `crypto/`, `security/` | Kernel cryptography and security compatibility layers |
| `init/`, `lib/` | Early user-space startup programs and small support library |
| `components/` | Higher-level system features: `apple-id/`, `audio/`, `brightness/`, `camera/`, `location/`, `metal/`, `sep/`, `statusbar/`, `tweaks/`, `wallpaper/`, and upstream reference data |
| `darwin/` | Darwin image preparation tools and injected/userland support |
| `userland/` | Project-owned small user-space programs, launchd jobs, and image build logic |
| `tools/` | Board/device/configuration/image/log/QEMU and validation utilities |
| `scripts/` | Human-run setup, release, and development scripts |
| `workbench/` | Host-side unit, model, integration, and QEMU tests |
| `Documentation/` | Architecture, build, porting, driver, hardware, and troubleshooting documentation |
| `samples/` | Example device package and configuration starting points |
| `build.config.*` | Separate configuration files for common, ARM64, loader, QEMU, Darwin, bench, and release builds |
| `Makefile`, `Kconfig`, `MAINTAINERS` | Top-level command interface, configuration entry point, and mapping between source files, tests, and docs |

### Important details found

1. **Kernel changes are separated from upstream XNU.** HakiOS documents a pinned upstream source, a patch series, and an overlay. Its assemble/export/verify scripts keep those changes reviewable.
2. **Board facts are data, not hardcoded driver assumptions.** The board and SoC descriptions are separate files. The loader, kernel, and other tools consume generated board information.
3. **Build configuration is split by purpose.** HakiOS has separate build configuration files rather than one giant configuration.
4. **Drivers have matching tests and documentation.** `MAINTAINERS` maps areas to source files, tests, docs, and feature/boot-argument names.
5. **Host tests are a first-class milestone.** Much of the driver and tooling logic is tested without connecting a phone.
6. **The device is not the common kernel.** The common kernel stays as device-neutral as possible; phone-specific facts and platform integration belong in a device package.
7. **The current branch is `common`.** The README and layout on this branch differ from older HakiOS layouts. This audit follows the inspected `common` branch, not an older directory map.

## Proposed Lacikaintosh layout

This is the target architecture to build toward, not a claim that all folders or functions already exist.

```text
Lacikaintosh/
├── Makefile
├── Kconfig
├── MAINTAINERS
├── build.config.common
├── build.config.arm64
├── build.config.arm64.llvm
├── build.config.loader
├── build.config.qemu
├── build.config.ios26.example
├── build.config.ios27.example
├── arch/
│   └── arm64/
│       ├── boot/
│       │   ├── dts/
│       │   │   └── hanoip/
│       │   │       ├── board.dts
│       │   │       ├── soc.dtsi
│       │   │       └── README.md
│       │   ├── src/
│       │   └── build.sh
│       ├── configs/
│       ├── include/
│       └── kernel/
├── kernel/
│   ├── UPSTREAM
│   ├── patches/
│   │   └── series
│   ├── overlay/
│   ├── assemble.sh
│   ├── export.sh
│   ├── verify.sh
│   ├── syntax-check.sh
│   └── build.sh
├── drivers/
│   ├── board/
│   └── iokit/
├── include/
│   └── board/
├── fs/
│   ├── apfs/
│   └── ramfs/
├── crypto/
├── security/
├── init/
├── lib/
├── components/
│   ├── audio/
│   ├── brightness/
│   ├── camera/
│   ├── location/
│   ├── metal/
│   ├── sep/
│   ├── statusbar/
│   ├── tweaks/
│   └── wallpaper/
├── darwin/
│   ├── tools/
│   └── userland/
├── userland/
├── tools/
├── scripts/
├── workbench/
├── devices/
│   └── hanoip/
├── Documentation/
├── samples/
└── firmware/
```

## Lacikaintosh-specific mapping

| Lacikaintosh area | What belongs there first |
|---|---|
| `arch/arm64/boot/dts/hanoip/` | Verified board/SoC facts only; keep unknown values explicitly marked |
| `arch/arm64/boot/src/` | Loader code only after the boot protocol and memory handoff are designed |
| `arch/arm64/kernel/` | ARM64 platform work that is actually required by the selected XNU base |
| `kernel/UPSTREAM` | Exact upstream XNU URL, tag, and commit once selected and verified |
| `kernel/patches/` | Reviewed, topic-separated patches against that exact upstream revision |
| `kernel/overlay/` | Original Lacikaintosh kernel files, with clear source/license headers |
| `drivers/board/` | HANOIP-independent driver logic and hardware drivers, added only when requirements are known |
| `drivers/iokit/` | IOKit interfaces/compatibility work, with no claim of matching Apple's private implementation |
| `components/` | Higher-level feature work, only after the required kernel and userspace interfaces exist |
| `darwin/` | Research and tooling for userland compatibility; do not commit Apple system images or proprietary binaries |
| `tools/`, `scripts/` | Reproducible checks and developer commands |
| `workbench/` | Host tests and hardware models before any physical-device validation |
| `Documentation/` | Architecture, build requirements, HANOIP evidence, compatibility gaps, and test records |
| `devices/hanoip/` | Existing device research profile and source references; avoid duplicating unverified board values |

## Build configuration plan

HakiOS's current branch uses separate configuration files such as `build.config.common`, `build.config.arm64`, `build.config.loader`, `build.config.qemu`, and `build.config.darwin27`. Lacikaintosh should follow that separation, while retaining the two version-specific iOS research templates already created.

The existing `configs/build.config.ios26.example` and `configs/build.config.ios27.example` are currently documentation templates only. They are not consumed by a build system yet. Before implementing a Makefile, we should agree on canonical paths and variable names so the templates do not conflict with the eventual build scripts.

## What not to copy blindly

- HakiOS's device-specific addresses, memory map, boot arguments, driver wiring, or UEFI assumptions.
- Its XNU patch files or driver code without reviewing their source, license, target revision, and applicability.
- Its board data for another phone.
- Its claims of working features as claims about HANOIP.
- Any Apple firmware, IPSW contents, proprietary binaries, private keys, or device-vendor firmware.

## Recommended implementation order

1. Reconcile this proposed layout with the existing Lacikaintosh files.
2. Finish the HANOIP hardware/source inventory and identify which facts are verified.
3. Choose and pin the exact upstream XNU revision for each target; do not assume one source revision automatically covers both iOS releases.
4. Implement a small, safe host-side Makefile with `help`, `lint`, `docs-check`, and `test` targets first.
5. Add board/SoC validation and a HANOIP package template.
6. Add the kernel assemble/patch/export/verify workflow only after the upstream source and licenses are settled.
7. Add loader, driver, Darwin userspace, and physical-device work as separate milestones with evidence.

**Current Lacikaintosh status remains RESEARCH. No XNU build or iOS boot on HANOIP is confirmed by this audit.**
