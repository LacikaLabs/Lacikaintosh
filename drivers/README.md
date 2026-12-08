# Driver development

**Status: RESEARCH — no complete HANOIP driver is claimed here.**

Drivers are divided by hardware ownership and interface:
- `board/`: hardware-specific Moto G60 / HANOIP implementations.
- `iokit/`: interfaces and compatibility layers needed by Darwin/XNU-facing drivers.

Every driver should eventually include:
- hardware identification and source provenance
- supported device/SoC revisions
- initialization and power-state design
- error handling and resource ownership
- host-side tests or a documented device test
- a status file distinguishing VERIFIED, OBSERVED, HYPOTHESIS and NOT TESTED

Never infer a working driver from a device-tree node alone. Do not copy proprietary firmware or undocumented secrets into the repository.
