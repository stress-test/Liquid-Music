import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import module


class ModuleTests(unittest.TestCase):
    def setUp(self):
        self.files = module.source_files(module.SOURCE)
        self.data = json.loads(self.files["manifest.json"])

    def check_manifest(self):
        self.files["manifest.json"] = json.dumps(self.data).encode()
        module.validate(self.files)

    def test_missing_cover(self):
        del self.files["images/disc.webp"]
        with self.assertRaisesRegex(ValueError, "Missing asset"):
            self.check_manifest()

    def test_unknown_page(self):
        self.data["bar"]["tabs"].append({"page": "missing"})
        with self.assertRaisesRegex(ValueError, "Unknown page"):
            self.check_manifest()

    def test_duplicate_page(self):
        self.data["pages"].append(self.data["pages"][0])
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            self.check_manifest()

    def test_unknown_selection(self):
        self.data["pages"][0]["blocks"].append({"when": "picks=missing"})
        with self.assertRaisesRegex(ValueError, "Invalid condition"):
            self.check_manifest()

    def test_rebuild(self):
        with TemporaryDirectory() as directory:
            first, second = (Path(directory) / name for name in ("a.zip", "b.zip"))
            module.pack(self.files, first)
            module.pack(dict(reversed(list(self.files.items()))), second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            module.compare(self.files, first)
            self.files["manifest.json"] += b"\n"
            with self.assertRaisesRegex(ValueError, "differs from source"):
                module.compare(self.files, first)
            self.files["unexpected.txt"] = b"unexpected"
            with self.assertRaisesRegex(ValueError, "entries"):
                module.compare(self.files, first)

    def test_checksum_mismatch(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "bad.mochyymodule.zip").write_bytes(b"broken")
            (root / "SHA256SUMS").write_text("0" * 64 + "  bad.mochyymodule.zip\n")
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                module.verify_releases(root)


if __name__ == "__main__":
    unittest.main()
