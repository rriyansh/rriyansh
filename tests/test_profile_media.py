import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.check_profile_media import ProfileImages, ROOT


class ProfileMediaTests(unittest.TestCase):
    def test_profile_images_are_present(self):
        parser = ProfileImages(ROOT)
        parser.feed((ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(parser.errors, [])

    def test_missing_fallback_and_alternative_are_reported(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "icon.svg").write_text("<svg/>", encoding="utf-8")
            parser = ProfileImages(root)
            parser.feed(
                '<picture><source srcset="missing.png 1x, icon.svg 2x">'
                '<img src="icon.svg"></picture>'
                '<img src="https://example.test/remote.png" alt="">'
            )
        self.assertEqual(len(parser.errors), 2)
        self.assertIn("missing local image missing.png", parser.errors[0])
        self.assertIn("missing an alt attribute", parser.errors[1])


if __name__ == "__main__":
    unittest.main()
