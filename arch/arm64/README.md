# ARM64 platform layer

Planned responsibilities:
- early ARM64 entry and exception setup
- CPU topology, PSCI and SMP integration
- interrupt controller and timer integration
- memory map and cache/MMU assumptions
- architecture-specific configuration and headers

HANOIP is the only initial target. Keep generic ARM64 mechanisms separate from board-specific facts. No bootable ARM64 kernel is produced by this scaffold.
