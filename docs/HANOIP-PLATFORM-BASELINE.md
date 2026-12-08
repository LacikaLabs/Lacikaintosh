# HANOIP platform baseline

**Status: reference-device-tree inventory only. No HANOIP XNU platform code or boot path is implemented yet.**

## Source and provenance

The factual inventory in `devices/hanoip/platform.json` is based on the
public `motorola-sm6150-devs/android_kernel_motorola_sm6150` repository,
branch `lineage-20`, under
`arch/arm64/boot/dts/qcom/`.

Relevant files include `sdmmagpie.dtsi`, the HANOIP board overlays, and
`sdmmagpie-hanoi-touchscreen.dtsi`. The DTS repository is Linux/GPL-2.0
source. Lacikaintosh records hardware facts and source paths; it does not
copy those DTS implementation files into the APSL-licensed XNU overlay.

## Evidence-backed starting points

- The HANOIP overlays identify `model = "hanoip"` and Qualcomm MSM ID 365.
- The SoC-level tree identifies `qcom,sdmmagpie`.
- Eight ARM64 CPU nodes are described, grouped 6+2, and use PSCI.
- PSCI is declared as `arm,psci-1.0` using the SMC conduit.
- The interrupt controller is declared as GICv3; a Qualcomm SDMMAGPIE PDC
  node is also present.
- The architectural timer is declared as `arm,armv8-timer`.
- The HANOIP common overlay includes a touchscreen description using
  `tchip,ilitek` on `qupv3_se6_spi`.

The exact board revision of the user's individual phone has not been read.
The public tree contains EVT1, DVT1 and DVT2 overlays; none is assumed to be
the user's revision. Device-tree declarations are reference evidence, not
proof that every component is populated or behaves identically on this unit.

## Not resolved yet

- Exact bootloader handoff and memory map for this individual phone.
- Runtime CPU/MPIDR observations and PSCI availability from the boot stage.
- Panel identity, display initialization sequence and touch-controller runtime
  response.
- Battery/charger IC details and complete audio routing.
- Wi-Fi and cellular hardware/firmware integration.
- A complete, independently validated device tree for the installed phone.

Bluetooth remains intentionally disabled by project policy.

## Validation

Run:

    python3 tools/validate_hanoip_platform.py
    python3 -m unittest discover -s tests -p 'test_hanoip_platform.py' -v

These checks validate the evidence inventory only. They do not probe the phone,
compile XNU, or prove hardware support.
