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

- `configs/` — version-specific research configuration examples
- `devices/hanoip/` — Moto G60 hardware research and known facts
- `docs/` — architecture, roadmap, and development notes
- `patches/` — patch policy and versioning documentation
- `scripts/` — local repository checks

## Development principles

1. Keep iOS 26 and iOS 27 research separate where their platform details differ.
2. Record evidence and test results; distinguish verified facts from hypotheses.
3. Never label a feature as working without a reproducible test on the target device.
4. Review the license and provenance of any external code before reuse.
5. Keep proprietary Apple firmware and binaries out of this repository.
6. Do not modify the phone's bootloader or partitions as part of documentation-only milestones.

## Current milestones

- [x] Establish project identity and repository structure
- [x] Document the HANOIP target and research boundaries
- [ ] Inventory the existing HANOIP kernel and device-tree sources
- [ ] Audit HakiOS build and patch infrastructure for license-compatible reuse
- [ ] Define reproducible host-side checks
- [ ] Document XNU/ARM64 compatibility gaps
- [ ] Establish evidence-based boot-validation criteria

## Disclaimer

Lacikaintosh is an independent research project and is not affiliated with, endorsed by, or sponsored by Apple or Motorola. iOS, Apple, iPhone, and related marks belong to their respective owners. Compatibility and feasibility are research questions, not established results.
