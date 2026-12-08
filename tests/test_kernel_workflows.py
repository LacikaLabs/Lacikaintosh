"""Integration tests for the XNU patch import/export workflow using tiny local Git fixtures."""
from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KERNEL = ROOT / "kernel"
TAG = "xnu-12377.121.6"


def run(args: list[str], cwd: Path | None = None, ok: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=True)
    if ok and result.returncode:
        raise AssertionError(
            f"command failed ({result.returncode}): {' '.join(args)}\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )
    return result


class KernelPatchWorkflowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="lacika-kernel-test-")
        self.base = Path(self.temp.name)
        self.project = self.base / "project"
        self.project.mkdir()
        shutil.copytree(KERNEL, self.project / "kernel")
        self.upstream = self.base / "upstream"
        self.upstream.mkdir()
        run(["git", "init", "-q", str(self.upstream)])
        run(["git", "config", "user.email", "tests@lacika.invalid"], cwd=self.upstream)
        run(["git", "config", "user.name", "Lacikaintosh Tests"], cwd=self.upstream)
        (self.upstream / "sample.c").write_text("int value(void) { return 1; }\n", encoding="utf-8")
        run(["git", "add", "sample.c"], cwd=self.upstream)
        run(["git", "commit", "-qm", "fixture upstream"], cwd=self.upstream)
        self.commit = run(["git", "rev-parse", "HEAD"], cwd=self.upstream).stdout.strip()
        run(["git", "tag", TAG], cwd=self.upstream)
        upstream_file = self.project / "kernel" / "UPSTREAM"
        upstream_file.write_text(
            "UPSTREAM_URL=https://github.com/apple-oss-distributions/xnu.git\n"
            f"UPSTREAM_TAG={TAG}\nUPSTREAM_COMMIT={self.commit}\n",
            encoding="utf-8",
        )
        self.series = self.project / "kernel" / "patches" / "series"
        # Keep each fixture isolated from real project patches in the source checkout.
        for existing_patch in (self.project / "kernel" / "patches").glob("*.patch"):
            existing_patch.unlink()
        self.series.write_text("# Ordered patch list\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def assemble(self, name: str) -> Path:
        destination = self.base / name
        run([
            "bash", str(self.project / "kernel" / "assemble.sh"),
            "--from", str(self.upstream), str(destination),
        ])
        return destination

    def make_patch(self, filename: str) -> Path:
        (self.upstream / "sample.c").write_text(
            "int value(void) { return 42; }\n", encoding="utf-8"
        )
        patch = self.base / filename
        patch.write_text(
            run(["git", "diff", "--binary", "HEAD"], cwd=self.upstream).stdout,
            encoding="utf-8",
        )
        run(["git", "checkout", "--", "sample.c"], cwd=self.upstream)
        return patch

    def test_import_patch_and_reassemble_round_trip(self) -> None:
        assembled = self.assemble("assembled-before-import")
        patch = self.make_patch("0001-sample-change.patch")
        run([
            "bash", str(self.project / "kernel" / "import-patch.sh"),
            str(patch), str(assembled),
        ])
        self.assertIn("0001-sample-change.patch", self.series.read_text(encoding="utf-8"))
        rebuilt = self.assemble("assembled-after-import")
        self.assertEqual(
            (rebuilt / "sample.c").read_text(encoding="utf-8"),
            "int value(void) { return 42; }\n",
        )
        duplicate = run([
            "bash", str(self.project / "kernel" / "import-patch.sh"),
            str(patch), str(assembled),
        ], ok=False)
        self.assertNotEqual(duplicate.returncode, 0)

    def test_import_rejects_invalid_patch_without_changing_series(self) -> None:
        assembled = self.assemble("assembled-invalid")
        invalid = self.base / "0001-invalid.patch"
        invalid.write_text("this is not a git patch\n", encoding="utf-8")
        before = self.series.read_text(encoding="utf-8")
        result = run([
            "bash", str(self.project / "kernel" / "import-patch.sh"),
            str(invalid), str(assembled),
        ], ok=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.series.read_text(encoding="utf-8"), before)

    def test_export_overlay_and_tracked_patch_then_reassemble(self) -> None:
        assembled = self.assemble("assembled-for-export")
        (assembled / "sample.c").write_text(
            "int value(void) { return 7; }\n", encoding="utf-8"
        )
        (assembled / "lacika_overlay.txt").write_text(
            "Lacikaintosh-owned fixture\n", encoding="utf-8"
        )
        run(["bash", str(self.project / "kernel" / "export.sh"), str(assembled)])
        overlay_file = self.project / "kernel" / "overlay" / "lacika_overlay.txt"
        self.assertTrue(overlay_file.is_file())
        patch_files = list((self.project / "kernel" / "patches").glob("*.patch"))
        self.assertEqual(len(patch_files), 1)
        rebuilt = self.assemble("assembled-after-export")
        self.assertEqual(
            (rebuilt / "sample.c").read_text(encoding="utf-8"),
            "int value(void) { return 7; }\n",
        )
        self.assertEqual(
            (rebuilt / "lacika_overlay.txt").read_text(encoding="utf-8"),
            "Lacikaintosh-owned fixture\n",
        )

    def test_export_refuses_nonempty_series(self) -> None:
        assembled = self.assemble("assembled-nonempty-series")
        self.series.write_text("# ordered\n0001-existing.patch\n", encoding="utf-8")
        (self.project / "kernel" / "patches" / "0001-existing.patch").write_text(
            "placeholder\n", encoding="utf-8"
        )
        result = run([
            "bash", str(self.project / "kernel" / "export.sh"), str(assembled)
        ], ok=False)
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
