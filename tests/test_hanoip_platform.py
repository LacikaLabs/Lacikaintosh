"""Tests for the evidence-labelled HANOIP platform inventory."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HanoipPlatformInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.profile = json.loads(
            (ROOT / "devices/hanoip/platform.json").read_text(encoding="utf-8")
        )

    def test_reference_profile_is_valid(self) -> None:
        from tools.validate_hanoip_platform import validate
        self.assertEqual(validate(self.profile), [])

    def test_individual_board_revision_is_not_guessed(self) -> None:
        from tools.validate_hanoip_platform import validate
        profile = dict(self.profile)
        profile["installed_phone_board_revision"] = "DVT1"
        self.assertIn(
            "do not infer the individual phone's board revision",
            validate(profile),
        )

    def test_boot_is_not_claimed(self) -> None:
        from tools.validate_hanoip_platform import validate
        profile = dict(self.profile)
        profile["boot_confirmed"] = True
        self.assertIn("boot_confirmed must remain false", validate(profile))

    def test_bluetooth_policy_is_preserved(self) -> None:
        from tools.validate_hanoip_platform import validate
        profile = json.loads(json.dumps(self.profile))
        profile["subsystem_evidence"]["bluetooth"]["status"] = "enabled"
        self.assertIn("Bluetooth must remain disabled by project policy", validate(profile))

    def test_source_revision_is_pinned(self) -> None:
        evidence = self.profile["evidence"]
        self.assertEqual(evidence["source_commit"], "ab5687e4937cbfaddc1bfa768e32c84472f20074")
        self.assertTrue(evidence["repository_archived"])

    def test_unpinned_source_is_rejected(self) -> None:
        from tools.validate_hanoip_platform import validate
        profile = json.loads(json.dumps(self.profile))
        profile["evidence"]["source_commit"] = "main"
        self.assertIn(
            "evidence.source_commit must be a full lowercase Git commit SHA",
            validate(profile),
        )

    def test_soc_marketing_name_is_not_invented(self) -> None:
        self.assertEqual(
            self.profile["soc_platform"]["marketing_soc_identity"],
            "not_established_by_this_device_tree_alone",
        )


if __name__ == "__main__":
    unittest.main()
