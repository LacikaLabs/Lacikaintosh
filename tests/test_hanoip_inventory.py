import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_hanoip", ROOT / "tools" / "validate_hanoip.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class HanoipInventoryTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(
            (ROOT / "devices" / "hanoip" / "hardware.json").read_text(encoding="utf-8")
        )

    def test_checked_in_profile_is_valid(self):
        self.assertEqual(MODULE.validate(self.data), [])

    def test_wrong_codename_is_rejected(self):
        self.data["device"]["codename"] = "unknown"
        self.assertTrue(any("codename" in error for error in MODULE.validate(self.data)))

    def test_soc_source_cannot_be_removed(self):
        self.data["device"]["soc_platform"]["source"] = ""
        self.assertTrue(any("cite sdmmagpie.dtsi" in error for error in MODULE.validate(self.data)))

    def test_board_revision_must_remain_unresolved(self):
        self.data["device"]["board_revision"]["value"] = "DVT1"
        self.assertTrue(any("board revision" in error for error in MODULE.validate(self.data)))

    def test_total_ram_must_not_be_guessed(self):
        self.data["device"]["memory"]["total_ram_bytes"] = 6144 * 1024 * 1024
        self.assertTrue(any("total RAM" in error for error in MODULE.validate(self.data)))

    def test_bluetooth_policy_cannot_be_enabled(self):
        self.data["project_policy"]["bluetooth"] = "enabled"
        self.assertTrue(any("Bluetooth" in error for error in MODULE.validate(self.data)))

    def test_unconfirmed_boot_cannot_be_marked_true(self):
        self.data["boot_confirmed"] = True
        self.assertTrue(any("boot_confirmed" in error for error in MODULE.validate(self.data)))


if __name__ == "__main__":
    unittest.main()
