# Motorola Moto G60 — HANOIP

## Target identity

| Field | Recorded value |
|---|---|
| Product | Motorola Moto G60 |
| Codename | hanoip |
| Architecture | ARM64 |
| Reported SoC platform | Qualcomm SM6150 family |
| Reported Android build | Android 12, build S2RIS32.32-20-9-9-2-3 |
| Project support status | Research |
| iOS boot status | Not confirmed |

Values above are an initial project inventory based on device information reported during project planning. Reconfirm them against device output and authoritative source files before using them as build assumptions.

## Required inventory

- Exact bootloader and boot-image format
- Kernel source revision and configuration
- Device-tree source and compiled DTB/DTBO mapping
- Memory map and reserved regions
- CPU topology, GIC, timers, and PSCI details
- Storage and filesystem layout
- Display, touch, GPU, audio, camera, Wi-Fi, Bluetooth, sensors, and power hardware
- Secure boot and verified-boot constraints

## Evidence log template

For each finding, record:

- Date and device build
- Command or test method
- Exact output or source path
- Result label: VERIFIED, OBSERVED, HYPOTHESIS, UNKNOWN, NOT WORKING, or NOT TESTED
- Limitations and follow-up work

## Safety and scope

This profile is documentation only. Do not infer that a device-tree entry proves a peripheral driver works. Do not make bootloader, partition, or firmware changes based on this inventory.
