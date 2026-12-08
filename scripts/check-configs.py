#!/usr/bin/env python3
"""Check Lacikaintosh research config templates; this does not build iOS."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "build.config.ios26.example": "ios26",
    "build.config.ios27.example": "ios27",
}
REQUIRED = {
    "PROJECT_NAME": "Lacikaintosh",
    "DEVICE": "hanoip",
    "ARCH": "arm64",
    "HAKIOS_INTEGRATION": "disabled",
    "CONFIG_STATUS": "template",
    "BOOT_CONFIRMED": "no",
}


def read_assignments(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def main() -> int:
    errors: list[str] = []
    config_dir = ROOT / "configs"

    for filename, expected_target in EXPECTED.items():
        path = config_dir / filename
        if not path.is_file():
            errors.append(f"missing: {path.relative_to(ROOT)}")
            continue

        values = read_assignments(path)
        if values.get("OS_TARGET") != expected_target:
            errors.append(
                f"{filename}: OS_TARGET must be {expected_target!r}"
            )

        for key, expected_value in REQUIRED.items():
            if values.get(key) != expected_value:
                errors.append(
                    f"{filename}: {key} must be {expected_value!r}"
                )

    if errors:
        print("Lacikaintosh config check: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Lacikaintosh config check: PASS")
    print("Both version templates are internally consistent.")
    print("This check does not compile, install, or boot iOS.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
