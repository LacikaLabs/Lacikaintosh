# HANOIP hardware inventory — Step 1

**Target:** Motorola Moto G60, codename `hanoip`  
**Inventory state:** source-backed preliminary inventory; handset board revision and live hardware identity are not yet confirmed.  
**Boot state:** not confirmed. This document is not a boot configuration or device tree.

## Evidence sources

The primary public reference used for this inventory is the archived Motorola HANOIP kernel tree, pinned to commit `ab5687e4937cbfaddc1bfa768e32c84472f20074` (branch `14`, pinned at commit `ab5687e4937cbfaddc1bfa768e32c84472f20074`, last branch commit inspected).

- [Kernel repository](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14), branch `14`
- [SDM Magpie SoC device tree](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi)
- [HANOIP common overlay](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-common-overlay.dtsi)
- [HANOIP DVT1 overlay](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-dvt1-overlay.dts)
- [HANOIP DVT2 overlay](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-dvt2-overlay.dts)
- [HANOIP EVT1 overlay](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoip-evt1-overlay.dts)
- [Hanoi display panel include](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/hanoi-panel.dtsi)
- [Hanoi touchscreen include](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/boot/dts/qcom/sdmmagpie-hanoi-touchscreen.dtsi)
- [HANOIP kernel defconfig](https://github.com/moto-hanoip/android_kernel_motorola_msm-4.14/blob/ab5687e4937cbfaddc1bfa768e32c84472f20074/arch/arm64/configs/vendor/hanoip_defconfig)

The source repository is archived. Pinning this commit makes the inventory reproducible even if the branch changes. This is evidence from the Android/Linux device support tree. It is not evidence that these Linux drivers can be reused directly in XNU.

## Source-backed findings

All source paths above are resolved against the pinned commit, not a moving branch head. The HANOIP source repository is third-party and archived; it is not represented as an official Motorola release.

| Area | Finding | Confidence / limitation |
|---|---|---|
| Platform family | DTS root uses `compatible = "qcom,sdmmagpie"`, `qcom,msm-id = <365 0x0>`, and `qcom,msm-name = "SDMMAGPIE"`. | Confirmed in referenced source tree; do not silently relabel this as a different Qualcomm marketing SoC. |
| CPU topology | Eight ARMv8 CPU nodes, CPU0 through CPU7, with PSCI enable method. | Eight logical CPU descriptions confirmed in common SoC DTS; exact live availability/topology still requires handset evidence. |
| PSCI | `arm,psci-1.0`, method `smc`. | Source-backed firmware interface declaration; not yet tested from a Lacikaintosh kernel. |
| Interrupts | `arm,gic-v3` GICD at `0x17a00000`, GICR at `0x17a60000`; Qualcomm PDC at `0x0b220000`. | Source-backed addresses; must not be accessed until boot-time mapping and firmware ownership are understood. |
| Architectural timer | `arm,armv8-timer`, clock-frequency `19200000`. | Source-backed DTS value; verify actual timer behavior and counter frequency on target. |
| Reserved memory | Multiple `no-map` carveouts for hypervisor, secure apps, shared memory, camera, modem, video, DSP, WLAN and GPU. | Ranges in DTS are reserved regions, **not total RAM size**. Preserve firmware-owned reservations; do not reuse them. |
| Display | HANOI panel include references Tianma ILI7807S, 1080×2460 video-mode panel data. | Strong source lead; exact panel fitted to this handset revision must be confirmed. |
| Touchscreen | SPI child uses `compatible = "tchip,ilitek"`, SPI bus node `qupv3_se6_spi`, reset GPIO 8 and IRQ GPIO 9. | Source-backed controller family/interface; exact controller silicon/revision needs live confirmation. |
| NFC | HANOIP common overlay describes `qcom,nq-nci` at I²C address `0x28`. | Source-backed; not yet part of the planned core driver milestone. |
| PMIC | SoC DTS includes PM6150 and PM6150L descriptions. | Source-backed platform integration; board power tree and exact populated components still need validation. |
| Storage | DTS aliases identify embedded UFS and controller node `ufshc_mem` at `0x1d84000`. | Source-backed; exact storage capacity/device identity is not inferred. |
| Board revision | Separate HANOIP overlays declare board IDs: EVT1 `0x4C 0xA100`, DVT1 `0x4C 0xB100`, DVT2 `0x4C 0xB200`. | Which overlay matches this physical XT2135-2 handset is **unknown**. Do not select one by guess. |

## Important unresolved facts

1. Read the actual device-tree identity from the user's handset or another trusted boot-time source to determine the board ID and overlay.
2. Establish the exact SoC commercial/part identity and silicon revision from authoritative live properties and kernel source.
3. Obtain the live memory map and RAM size. Do not treat reserved-memory carveouts as RAM capacity.
4. Confirm CPU online state, MPIDR values, GIC version/firmware ownership and timer frequency on the handset.
5. Confirm exact panel, touch-controller, PMIC, storage, audio and wireless components.

## Bluetooth project policy

The Android DTS contains Bluetooth-related power-supply declarations. That is evidence the Android platform tree accounts for Bluetooth hardware; it does **not** override Lacikaintosh's project requirement.

**Lacikaintosh HANOIP target policy: Bluetooth remains unsupported and disabled.** Do not add Bluetooth drivers, services, userspace interfaces or enablement paths as part of this port. Keep Wi-Fi work independently scoped.

## Engineering guardrails

- Treat Linux DTS as hardware evidence, not as XNU-ready code.
- Do not copy Linux driver implementations into XNU without a separate compatibility and licensing review.
- Do not invent a board revision, register map, RAM size, peripheral model or driver status.
- Do not access physical registers until mapping, privilege level, reserved regions and firmware ownership are established.
- No flashing, bootloader changes or device writes are part of this inventory step.

**Step 1 result:** a source-backed preliminary inventory exists. The physical board revision and live handset confirmation remain open items.
