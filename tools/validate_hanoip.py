#!/usr/bin/env python3
"""Validate the conservative HANOIP inventory; this does not probe or modify a phone."""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "devices" / "hanoip" / "hardware.json"


def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be a JSON object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    device = data.get("device")
    if not isinstance(device, dict):
        return errors + ["device must be an object"]
    expected = {
        "manufacturer": "Motorola",
        "product": "Moto G60",
        "codename": "hanoip",
        "architecture": "arm64",
        "android_version": "12",
        "android_build": "S2RIS32.32-20-9-9-2-3",
    }
    for key, value in expected.items():
        if device.get(key) != value:
            errors.append(f"device.{key} must equal {value!r}")
    soc = device.get("soc_family")
    if not isinstance(soc, dict) or not isinstance(soc.get("value"), str):
        errors.append("device.soc_family must contain a string value")
    elif soc.get("evidence_status") not in {
        "reported_unverified", "verified_from_source", "verified_on_device"
    }:
        errors.append("device.soc_family.evidence_status is not a recognized evidence state")
    if data.get("support_status") != "research":
        errors.append("support_status must remain 'research' until support is demonstrated")
    if data.get("boot_confirmed") is not False:
        errors.append("boot_confirmed must remain false until reproducible boot evidence exists")
    if not isinstance(data.get("warning"), str) or not data["warning"].strip():
        errors.append("warning must explain that this is inventory metadata only")
    return errors


def main() -> int:
    try:
        data = json.loads(PROFILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"HANOIP inventory check: FAIL: {exc}")
        return 1
    errors = validate(data)
    if errors:
        print("HANOIP inventory check: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("HANOIP inventory check: PASS")
    print("Metadata is structurally valid; hardware values remain subject to evidence review.")
    print("No phone was probed or modified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
