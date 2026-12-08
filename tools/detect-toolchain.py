#!/usr/bin/env python3
"""Report host compiler, linker, SDK, and ARM64 tooling capabilities.

Detection is informational only: finding tools does not mean XNU can be built.
No packages are installed and no SDK or firmware is downloaded.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

TOOLS = (
    "git", "make", "python3", "clang", "clang++", "ld.lld", "ld64.lld",
    "llvm-ar", "llvm-nm", "llvm-objcopy", "llvm-objdump", "llvm-readobj",
    "llvm-config", "xcrun", "xcodebuild",
)


def command_version(command: str) -> str | None:
    path = shutil.which(command)
    if not path:
        return None
    for args in ([path, "--version"], [path, "-version"], [path, "-v"]):
        try:
            result = subprocess.run(args, text=True, capture_output=True, timeout=3)
        except (OSError, subprocess.TimeoutExpired):
            continue
        output = (result.stdout or result.stderr).strip().splitlines()
        if output:
            return output[0][:240]
    return "available (version query unsupported)"


def clang_targets() -> list[str]:
    clang = shutil.which("clang")
    if not clang:
        return []
    try:
        result = subprocess.run(
            [clang, "--print-targets"], text=True, capture_output=True, timeout=5
        )
    except (OSError, subprocess.TimeoutExpired):
        return []
    targets: list[str] = []
    for line in result.stdout.splitlines():
        stripped = line.strip()
        if stripped and not stripped.startswith(("Registered Targets:", "Name")):
            first = stripped.split()[0]
            if first.replace("_", "").replace("-", "").isalnum():
                targets.append(first)
    return targets


def sdk_info() -> dict[str, object]:
    env_sdk = os.environ.get("SDKROOT", "").strip()
    candidates = [
        Path(env_sdk) if env_sdk else None,
        Path("/Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs"),
        Path("/Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs"),
        Path("/Library/Developer/CommandLineTools/SDKs"),
    ]
    existing = [str(path) for path in candidates if path and path.exists()]
    return {
        "SDKROOT": env_sdk or None,
        "sdk_paths_found": existing,
        "note": "SDK presence is not proof of a supported or licensed XNU build environment.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()

    tools = {
        name: {"path": shutil.which(name), "version": command_version(name)}
        for name in TOOLS
    }
    targets = clang_targets()
    report = {
        "schema_version": 1,
        "host": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python": platform.python_version(),
        },
        "tools": tools,
        "clang_targets": targets,
        "arm64_target_visible": any(
            token in target.lower() for target in targets
            for token in ("aarch64", "arm64")
        ),
        "sdk": sdk_info(),
        "assessment": {
            "status": "CAPABILITY_INVENTORY_ONLY",
            "kernel_build_ready": False,
            "reason": (
                "Tool presence and target listing do not establish the complete "
                "Apple XNU toolchain, SDK compatibility, platform configuration, "
                "or a successful kernel build."
            ),
        },
    }

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print("Lacikaintosh toolchain capability report")
        print(f"Host: {report['host']['system']} {report['host']['release']} ({report['host']['machine']})")
        for name, info in tools.items():
            state = info["path"] or "not found"
            version = f" — {info['version']}" if info["version"] else ""
            print(f"  {name}: {state}{version}")
        print(f"Clang ARM64 target visible: {'yes' if report['arm64_target_visible'] else 'no'}")
        print(f"SDK paths found: {', '.join(existing for existing in report['sdk']['sdk_paths_found']) or 'none'}")
        print("Assessment: CAPABILITY_INVENTORY_ONLY")
        print("Kernel build ready: NO (not established by detection)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
