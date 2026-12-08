import importlib.util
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
        import json
        self.data = json.loads(
            (ROOT / "devices" / "hanoip" / "hardware.json").read_text(encoding="utf-8")
        )

    def test_checked_in_profile_is_valid(self):
        self.assertEqual(MODULE.validate(self.data), [])

    def test_wrong_codename_is_rejected(self):
        self.data["device"]["codename"] = "unknown"
        self.assertTrue(any("codename" in error for error in MODULE.validate(self.data)))

    def test_unverified_soc_is_explicit(self):
        self.data["device"]["soc_family"]["evidence_status"] = "guess"
        self.assertTrue(any("evidence_status" in error for error in MODULE.validate(self.data)))

    def test_unconfirmed_boot_cannot_be_marked_true(self):
        self.data["boot_confirmed"] = True
        self.assertTrue(any("boot_confirmed" in error for error in MODULE.validate(self.data)))


if __name__ == "__main__":
    unittest.main()
