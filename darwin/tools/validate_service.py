#!/usr/bin/env python3
"""Validate Lacikaintosh's conservative Darwin service-manifest subset.

This tool parses plist data only. It never launches a process, installs a
service, changes the host, or claims to implement Apple's launchd.
"""
from __future__ import annotations

import argparse
import plistlib
import re
import sys
from pathlib import Path
from typing import Any

_LABEL = re.compile(r"^[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+$")
_PATH_KEYS = ("StandardOutPath", "StandardErrorPath")


def validate_service(data: Any) -> list[str]:
    """Return validation errors for the supported service-manifest subset."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["property-list root must be a dictionary"]

    label = data.get("Label")
    if not isinstance(label, str) or not _LABEL.fullmatch(label):
        errors.append("Label must be a reverse-DNS-style string")

    arguments = data.get("ProgramArguments")
    if not isinstance(arguments, list) or not arguments:
        errors.append("ProgramArguments must be a non-empty array")
    else:
        if not all(isinstance(item, str) and item and "\x00" not in item for item in arguments):
            errors.append("every ProgramArguments item must be a non-empty string without NUL")
        elif not Path(arguments[0]).is_absolute():
            errors.append("ProgramArguments[0] must be an absolute executable path")

    if "RunAtLoad" in data and not isinstance(data["RunAtLoad"], bool):
        errors.append("RunAtLoad must be a boolean")

    if "KeepAlive" in data and not isinstance(data["KeepAlive"], (bool, dict)):
        errors.append("KeepAlive must be a boolean or dictionary")

    if "StartInterval" in data:
        interval = data["StartInterval"]
        if isinstance(interval, bool) or not isinstance(interval, int) or interval <= 0:
            errors.append("StartInterval must be a positive integer")

    for key in _PATH_KEYS:
        if key in data:
            value = data[key]
            if not isinstance(value, str) or not Path(value).is_absolute():
                errors.append(f"{key} must be an absolute path string")

    return errors


def validate_file(path: Path) -> list[str]:
    """Load an XML or binary plist and validate its supported fields."""
    try:
        with path.open("rb") as stream:
            data = plistlib.load(stream)
    except (OSError, plistlib.InvalidFileException, ValueError) as exc:
        return [f"cannot read property list: {exc}"]
    return validate_service(data)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plist", type=Path, help="service property-list file to inspect")
    args = parser.parse_args(argv)

    errors = validate_file(args.plist)
    if errors:
        print(f"Darwin service manifest: FAIL ({args.plist})")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Darwin service manifest: PASS ({args.plist})")
    print("Validated the Lacikaintosh manifest subset; no service was executed or installed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
