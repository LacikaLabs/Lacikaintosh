# Lacikaintosh

**Research project for iOS 26 and iOS 27 platform compatibility on the Motorola Moto G60 (HANOIP).**

Lacikaintosh investigates what would be required to bring Apple's genuine iOS platform to the Moto G60 by researching Darwin/XNU, ARM64 platform integration, device hardware, drivers, boot flow, and userspace compatibility.

> **Current status: RESEARCH — no iOS boot on HANOIP has been demonstrated or confirmed.**

## Project identity

| Item | Target |
|---|---|
| Device | Motorola Moto G60 |
| Device codename | HANOIP |
| CPU architecture | ARM64 |
| OS targets | iOS 26 and iOS 27 |
| Kernel research | Darwin / XNU |
| Project state | Research |
| Boot state | Not confirmed |

## Important technical distinction

Darwin/XNU is a kernel and operating-system foundation, not the complete iOS product. A genuine iOS port would also require compatible Apple userspace components, platform services, drivers, security and boot integration, and device-specific adaptation. A successful kernel build alone would not demonstrate that iOS boots.

This repository contains original research, documentation, configuration examples, and validation tools. It does **not** contain Apple firmware, IPSW images, proprietary binaries, signing material, or claims of working iOS support.

## Repository layout

- `arch/arm64/` — ARM64 boot and architecture integration research
- `kernel/` — pinned XNU source integration, overlay, patch series and verification
- `drivers/board/` — HANOIP hardware-driver research
- `drivers/iokit/` — Darwin-facing driver interface research
- `components/` — platform component research, including Apple ID and App Store
- `darwin/` and `userland/` — Darwin and project-owned userspace research
- `devices/hanoip/` — Moto G60 hardware inventory and evidence
- `configs/` — iOS 26 and iOS 27 research configuration examples
- `tools/`, `scripts/`, `workbench/` — safe host-side utilities and tests
- `docs/` — architecture, roadmap, status, HakiOS audit and App Store research
- `patches/` — project-wide patch policy and versioning documentation

Most hardware and userspace subsystem directories currently contain design notes or limited validation code. They are not working drivers or services.

## Development principles

1. Keep iOS 26 and iOS 27 research separate where their platform details differ.
2. Record evidence and test results; distinguish verified facts from hypotheses.
3. Never label a feature as working without a reproducible test on the target device.
4. Review the license and provenance of any external code before reuse.
5. Keep proprietary Apple firmware and binaries out of this repository.
6. Do not modify the phone's partitions as part of source-infrastructure milestones.
7. Keep Apple ID, App Store installation, purchases, activation and device trust as separate compatibility questions.

## Current milestones

- [x] Establish project identity and repository structure
- [x] Document the HANOIP target and research boundaries
- [x] Audit HakiOS architecture as a reference without importing its code
- [x] Add initial kernel, ARM64, driver, Darwin and component scaffolding
- [x] Document Apple ID and App Store research requirements
- [x] Pin a public XNU baseline and add initial source assembly tooling
- [x] Add an ordered (currently empty) XNU patch series
- [ ] Implement and test a safe overlay/patch export round-trip
- [ ] Establish a reproducible XNU build toolchain and ARM64 configuration
- [ ] Inventory the existing HANOIP kernel and device-tree sources
- [ ] Document XNU/HANOIP compatibility gaps
- [ ] Establish evidence-based boot-validation criteria

## Safe host checks

Run `make check` for offline configuration, metadata, native-component and Python tests. Run `make kernel-verify` separately to fetch the pinned public XNU source and verify source assembly. Neither command builds iOS, tests hardware, installs applications or boots the phone.

## Disclaimer

Lacikaintosh is an independent research project and is not affiliated with, endorsed by, or sponsored by Apple or Motorola. iOS, Apple, iPhone, and related marks belong to their respective owners. Compatibility and feasibility are research questions, not established results.
