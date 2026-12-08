# Motorola Moto G60 — HANOIP

## Target identity

| Field | Recorded value |
|---|---|
| Product | Motorola Moto G60 |
| Model | XT2135-2 |
| Codename | hanoip |
| Architecture | ARM64 |
| SoC platform | SDM Magpie (`qcom,sdmmagpie`; MSM ID 365) |
| Android build | S2RIS32.32-20-9-9-2-3 |
| Project support status | Research |
| iOS boot status | Not confirmed |

The HANOIP device-tree family and SDM Magpie SoC description have been located in the archived Motorola kernel source tree at commit `ab5687e4937cbfaddc1bfa768e32c84472f20074`. See [platform.json](platform.json) and [HARDWARE-INVENTORY.md](HARDWARE-INVENTORY.md) for the recorded CPU, PSCI, GIC, PDC, timer and board-overlay findings, plus exact source paths and evidence limits.

## Step 1 — hardware identification

### Confirmed from source

- Eight ARMv8 CPU entries are described.
- CPU entries 0–5 have capacity value 1024; entries 6–7 have capacity value 1740.
- CPU bring-up is described through PSCI, with PSCI 1.0 using the SMC conduit.
- The SoC device tree describes a GICv3 distributor and redistributor region, plus a Qualcomm PDC.
- An ARMv8 architectural timer node is described with a 19.2 MHz clock-frequency property.
- HANOIP EVT1, DVT1 and DVT2 overlay variants exist in the source tree.

### Still unknown for this physical handset

- Which HANOIP board revision / overlay is selected by this XT2135-2.
- The exact boot-time DTB/DTBO set and overlay selection.
- Runtime memory map, reserved-memory layout and bootloader handoff details.
- Whether the values in the Linux device tree match the runtime firmware configuration.
- Any Darwin/XNU driver compatibility or successful hardware initialization.

## Evidence log rules

For each finding, record the source path or command, source revision, exact value, and evidence label: VERIFIED_FROM_SOURCE, OBSERVED_ON_DEVICE, HYPOTHESIS, UNKNOWN, NOT_WORKING, or NOT_TESTED.

A device-tree node is not proof that a Darwin driver exists or that the hardware works under XNU.

## Licensing and provenance

The cited third-party device-tree files contain GPL-2.0 notices. This inventory records factual hardware descriptions and does not copy their source code. Any future code reuse requires a separate license and provenance review.

## Safety and scope

This profile is documentation only. Do not infer that a device-tree entry proves a peripheral driver works. Do not make bootloader, partition, or firmware changes based on this inventory. Bluetooth remains intentionally unsupported.
