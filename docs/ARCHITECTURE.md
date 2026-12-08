# Lacikaintosh architecture

## Scope

Lacikaintosh studies the feasibility of iOS 26 and iOS 27 platform compatibility on the Motorola Moto G60 (HANOIP). The architecture is deliberately divided into research layers so that a result in one layer is not mistaken for a working operating system.

## Layers

1. **Host development environment** — source control, compilers, static checks, and reproducible scripts.
2. **Build and patch orchestration** — versioned configuration, ordered patch metadata, and provenance records. HakiOS is an engineering reference; reuse requires source inspection and license review.
3. **Darwin/XNU research** — kernel source, supported architecture assumptions, required platform abstractions, and build feasibility.
4. **HANOIP platform layer** — boot handoff, device tree, interrupt controller, timers, memory map, power management, and peripheral inventory.
5. **Drivers and services** — hardware support researched independently and marked with evidence-based status.
6. **iOS userspace compatibility** — required Apple frameworks, services, launch environment, security model, and platform dependencies. Kernel availability alone is insufficient.
7. **Validation** — host tests, emulator tests where meaningful, and separately recorded physical-device results.

## Version separation

iOS 26 and iOS 27 have separate configuration examples and research notes. Do not assume kernel interfaces, device support, userspace components, or security requirements are identical between releases.

## Evidence labels

Use these labels in documentation:

- **VERIFIED** — supported by a reproducible test or authoritative source.
- **OBSERVED** — directly observed, with the method and environment recorded.
- **HYPOTHESIS** — plausible but not yet demonstrated.
- **UNKNOWN** — insufficient evidence.
- **NOT WORKING** — tested and failed under the stated conditions.
- **NOT TESTED** — no test has been performed.

## Non-goals for the initial scaffold

- Claiming that iOS boots on HANOIP.
- Treating a generic ARM64 build as proof of device compatibility.
- Committing Apple firmware, proprietary binaries, private keys, or signing credentials.
- Copying HakiOS code before checking its license and provenance.
