# ARM64 platform layer

The first Lacikaintosh-owned XNU helper is under
`kernel/overlay/osfmk/arm64/lacika_platform.{h,c}`. It validates a versioned
platform descriptor; it does not initialize hardware or identify HANOIP.

Planned HANOIP responsibilities, to be implemented only from verified
hardware evidence:
- early ARM64 entry and exception setup
- CPU topology, PSCI and SMP integration
- interrupt controller and timer integration
- memory map and cache/MMU assumptions
- board-specific platform configuration

Generic ARM64 mechanisms must remain separate from HANOIP-specific facts.
No bootable ARM64 kernel is produced by the current source addition.
