# HANOIP Device Tree Analysis — Step 2

**Target:** Motorola Moto G60 (XT2135-2), codename `hanoip`  
**Status:** source analysis completed; physical board-overlay selection remains unresolved.  
**Boot status:** Lacikaintosh/XNU boot is not confirmed.

## 1. Source provenance

This analysis uses the archived public HANOIP Linux kernel tree, pinned to commit `ab5687e4937cbfaddc1bfa768e32c84472f20074`:

- [Pinned Qualcomm DTS directory](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/tree/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom)
- [`sdmmagpie.dtsi`](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi)
- [`sdmmagpie-moto-base.dtsi`](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-moto-base.dtsi)
- [`sdmmagpie-hanoi-base.dts`](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoi-base.dts)
- [HANOIP common overlay](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-common-overlay.dtsi)
- HANOIP board overlays: [EVT1](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-evt1-overlay.dts), [DVT1](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-dvt1-overlay.dts), [DVT2](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-dvt2-overlay.dts)
- [HANOI touchscreen include](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoi-touchscreen.dtsi)
- [HANOI panel include](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/hanoi-panel.dtsi)

This is third-party Linux device-tree metadata. It is not an official Motorola XNU platform description. This document records findings and does not copy Linux driver implementation code.

## 2. Include and overlay structure

The source describes a layered platform rather than one self-contained HANOIP file:

1. `sdmmagpie.dtsi` supplies the common SDM Magpie SoC description.
2. `sdmmagpie-moto-base.dtsi` includes the SoC description and applies Motorola common base changes.
3. `sdmmagpie-hanoi-base.dts` includes the Motorola base and applies Hanoi-family changes.
4. `sdmmagpie-hanoip-common-overlay.dtsi` includes shared HANOIP peripherals and configuration, including display, battery/thermal, sensors, touchscreen and audio.
5. One board-specific HANOIP overlay (EVT1, DVT1 or DVT2) adds its board ID and camera configuration.

The exact DTB/DTBO packaging and selection path for this handset has not yet been traced. Do not assume that reading an overlay file proves that the bootloader selected it.

## 3. SoC and board identity

The common SoC DTS root declares:

- `model = "Qualcomm Technologies, Inc. SDMMAGPIE"`
- `compatible = "qcom,sdmmagpie"`
- `qcom,msm-id = <365 0x0>`
- `qcom,msm-name = "SDMMAGPIE"`

The three HANOIP overlay files all retain MSM ID 365 and differ in board ID:

| Overlay | Board ID |
|---|---|
| EVT1 | `0x4C 0xA100` |
| DVT1 | `0x4C 0xB100` |
| DVT2 | `0x4C 0xB200` |

The user's handset reports `ro.boot.hardware.revision=pvt` and `ro.boot.revision=pvt`. These Android properties do **not** map to any of the three overlay IDs based on the evidence currently available. The exact board ID and selected overlay remain unknown.

The phone also reports `ro.board.platform=sm6150`, `ro.soc.model=SM7150`, `ro.soc.manufacturer=QTI`, and sysfs machine `SDMMAGPIE` / SoC ID `365`. Preserve these as separate observations. Do not replace the source DTS identity with an inferred commercial chipset name.

## 4. CPU and firmware interface

The common SoC description contains eight ARMv8 CPU nodes:

- CPU0–CPU5 belong to the first cluster in the DTS CPU map.
- CPU6–CPU7 belong to the second cluster.
- All CPU nodes declare `enable-method = "psci"`.
- PSCI is declared as `arm,psci-1.0` using the `smc` method.

The `capacity-dmips-mhz` values and scheduler energy-cost tables are Linux scheduling metadata, not measured operating frequencies. The DTS topology is source evidence; live CPU online state and firmware behavior have not been tested by Lacikaintosh.

**XNU implication:** a future platform implementation needs a verified ARM64 entry environment, CPU topology, secondary CPU startup strategy and PSCI calling convention. Merely copying the Linux CPU nodes into a new file does not implement these functions.

## 5. Interrupt controller and timer

The SoC DTS declares:

- GICv3 interrupt controller.
- GIC distributor base `0x17A00000`, size `0x10000`.
- GIC redistributor base `0x17A60000`, size `0x100000`.
- Qualcomm SDM Magpie PDC at `0x0B220000`, size `0x400`.
- Architectural ARMv8 timer with declared clock frequency `19200000` Hz and PPI list `1, 2, 3, 0`.

These are source-declared values, not permission to access physical registers. Before any XNU driver uses them, the project must establish the actual boot-time memory map, address translation, interrupt routing, security state and firmware ownership.

## 6. Memory and reserved regions

The common DTS contains multiple `reserved-memory` entries marked `no-map`, including regions associated with the hypervisor, boot firmware, secure applications, shared memory, camera, modem, video, DSP, WLAN, NPU, IPA and GPU.

Important distinction: these carveouts are **not** the total physical RAM map. Their presence does not tell us the full installed RAM capacity or the complete memory layout passed to a future kernel. Some ranges are owned by secure firmware or other subsystems and must not be reused casually.

The handset's complete live memory map and exact usable RAM range remain unresolved. No memory allocator or XNU physical-memory map should be based on guessed ranges.

## 7. Peripheral evidence

| Area | Source finding | Current confidence |
|---|---|---|
| Touch | HANOI include declares `tchip,ilitek` on QUPv3 SE6 SPI, maximum SPI frequency 12 MHz, reset GPIO 8 and IRQ GPIO 9. | Linux source declaration; exact fitted controller/revision not live-confirmed. |
| Display | HANOI panel include references a Tianma ILI7807S 1080×2460 DSI panel and panel power/configuration nodes. | Source-backed panel candidate; exact fitted panel still needs physical confirmation. |
| NFC | HANOIP common overlay declares `qcom,nq-nci` on QUPv3 SE2 I²C at address `0x28`, with GPIO-based control/interrupt signals. | Source declaration; not an XNU driver. |
| Storage | SoC aliases identify embedded UFS through `ufshc_mem`; the Motorola common overlay adjusts UFS configuration. | Source declaration; no XNU UFS support established. |
| Battery / thermal | Common overlay includes Hanoi battery and thermal configuration. | Source lead; exact live component configuration unresolved. |
| Audio | Common overlay includes SDM Magpie and Hanoi audio overlays. | Source lead; codec/routing and XNU implementation unresolved. |
| Camera | Board-specific EVT1/DVT1/DVT2 overlays include different camera sensor overlay files. | Another reason not to guess the board revision. |
| Wi-Fi / modem | Reserved-memory and platform references exist, but this pass has not identified a complete XNU-usable interface or driver. | Research required. |
| Bluetooth | Linux reference sources may contain Bluetooth-related platform declarations. | Lacikaintosh policy remains Bluetooth unsupported and disabled. |

## 8. What this means for Lacikaintosh

The Linux DTS is useful as a structured hardware map, but XNU cannot consume Linux's Qualcomm driver stack or assume Linux-specific bindings. Lacikaintosh must implement and validate its own platform layer.

Recommended order for the next engineering work:

1. Trace the Android boot image / DTB / DTBO packaging and identify how the boot chain chooses the board overlay. Do not flash or modify anything during this investigation.
2. Determine whether the running handset can expose its selected live Device Tree through a permitted read-only interface. The earlier Termux read of `/proc/device-tree/compatible` was denied, so that value is still unknown.
3. Resolve the physical board ID/overlay without treating `pvt` as an overlay ID.
4. Reconcile the complete memory map and reserved regions from the selected tree and boot handoff.
5. Create a Lacikaintosh-owned platform description based on verified facts, then plan XNU CPU, interrupt, timer and console bring-up.

## 9. Explicit non-claims

This analysis does not claim:

- that Lacikaintosh boots on the Moto G60;
- that any Linux driver works under XNU;
- that the EVT1, DVT1 or DVT2 overlay is selected by this handset;
- that the DTS reserved-memory ranges describe all physical RAM;
- that source-declared peripheral addresses are safe to access from XNU.

**Step 2 result:** the pinned HANOIP Device Tree hierarchy, SoC identity, board-overlay IDs, CPU/PSCI, GIC/timer, reserved-memory categories and major peripheral declarations have been analyzed. The live overlay selection and full boot-time memory map remain open research items.
