import plistlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "darwin" / "tools"))
from validate_service import validate_file, validate_service  # noqa: E402


def valid_manifest():
    return {
        "Label": "org.lacika.logd",
        "ProgramArguments": ["/usr/libexec/lacika-logd", "--once"],
        "RunAtLoad": False,
        "StartInterval": 60,
        "StandardOutPath": "/var/log/lacika-logd.log",
    }


class DarwinServiceManifestTests(unittest.TestCase):
    def test_valid_manifest_passes(self):
        self.assertEqual(validate_service(valid_manifest()), [])

    def test_label_must_be_reverse_dns_style(self):
        data = valid_manifest()
        data["Label"] = "lacika"
        self.assertTrue(any("Label" in item for item in validate_service(data)))

    def test_executable_path_must_be_absolute(self):
        data = valid_manifest()
        data["ProgramArguments"][0] = "lacika-logd"
        self.assertTrue(any("absolute executable" in item for item in validate_service(data)))

    def test_arguments_must_be_strings(self):
        data = valid_manifest()
        data["ProgramArguments"].append(42)
        self.assertTrue(any("ProgramArguments item" in item for item in validate_service(data)))

    def test_start_interval_must_be_positive_integer(self):
        data = valid_manifest()
        data["StartInterval"] = 0
        self.assertTrue(any("StartInterval" in item for item in validate_service(data)))

    def test_boolean_is_not_accepted_as_interval(self):
        data = valid_manifest()
        data["StartInterval"] = True
        self.assertTrue(any("StartInterval" in item for item in validate_service(data)))

    def test_non_dictionary_root_is_rejected(self):
        self.assertTrue(validate_service(["not", "a", "dictionary"]))

    def test_xml_plist_file_is_read_and_validated(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "service.plist"
            path.write_bytes(plistlib.dumps(valid_manifest()))
            self.assertEqual(validate_file(path), [])

    def test_invalid_plist_file_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.plist"
            path.write_text("not a plist", encoding="utf-8")
            self.assertTrue(validate_file(path))


if __name__ == "__main__":
    unittest.main()
