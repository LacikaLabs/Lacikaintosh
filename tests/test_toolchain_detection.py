"""Tests for the informational toolchain capability report."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DETECTOR = ROOT / "tools" / "detect-toolchain.py"


class ToolchainDetectionTests(unittest.TestCase):
    def test_json_report_is_complete_and_does_not_claim_build_readiness(self) -> None:
        result = subprocess.run(
            [sys.executable, str(DETECTOR), "--json"],
            text=True,
            capture_output=True,
            timeout=15,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["schema_version"], 1)
        self.assertIn("clang", report["tools"])
        self.assertIn("ld.lld", report["tools"])
        self.assertIn("arm64_target_visible", report)
        self.assertEqual(
            report["assessment"]["status"], "CAPABILITY_INVENTORY_ONLY"
        )
        self.assertFalse(report["assessment"]["kernel_build_ready"])

    def test_text_report_labels_detection_as_inventory_only(self) -> None:
        result = subprocess.run(
            [sys.executable, str(DETECTOR)],
            text=True,
            capture_output=True,
            timeout=15,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("CAPABILITY_INVENTORY_ONLY", result.stdout)
        self.assertIn("Kernel build ready: NO", result.stdout)


if __name__ == "__main__":
    unittest.main()
