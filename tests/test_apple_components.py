import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, relative_path):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


apple_id = load_module("apple_id_capabilities", "components/apple-id/validate_capabilities.py")
app_store = load_module("app_store_catalog", "components/app-store/validate_catalog.py")


class AppleIDInventoryTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "components/apple-id/capabilities.json").read_text())

    def test_inventory_is_valid(self):
        self.assertEqual(apple_id.validate(self.data), [])

    def test_unknown_status_is_rejected(self):
        self.data["capabilities"][0]["status"] = "working_magic"
        self.assertTrue(apple_id.validate(self.data))

    def test_security_boundary_is_required(self):
        del self.data["capabilities"][0]["security_boundary"]
        self.assertTrue(any("security_boundary" in e for e in apple_id.validate(self.data)))


class AppStoreCatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "components/app-store/catalog.json").read_text())

    def test_synthetic_catalog_is_valid(self):
        self.assertEqual(app_store.validate(self.data), [])

    def test_real_download_claim_is_rejected(self):
        self.data["items"][0]["availability"] = "downloadable"
        self.assertTrue(any("fixture_only" in e for e in app_store.validate(self.data)))

    def test_invalid_bundle_identifier_is_rejected(self):
        self.data["items"][0]["bundle_id"] = "not-valid"
        self.assertTrue(any("bundle_id" in e for e in app_store.validate(self.data)))


if __name__ == "__main__":
    unittest.main()
