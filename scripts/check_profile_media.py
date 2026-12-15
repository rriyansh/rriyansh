"""Check the local HTML image references in the GitHub profile README."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class ProfileImages(HTMLParser):
    def __init__(self, root: Path):
        super().__init__()
        self.root = root.resolve()
        self.errors: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag not in {"img", "source"}:
            return
        fields = dict(attrs)
        if tag == "img" and "alt" not in fields:
            self.errors.append(f"line {self.getpos()[0]}: image is missing an alt attribute")
        src = fields.get("src")
        if src:
            self.check_asset(src)
        srcset = fields.get("srcset", "")
        # The profile uses relative image paths, not inline data URL candidates.
        if srcset and not srcset.startswith("data:"):
            for candidate in srcset.split(","):
                parts = candidate.split()
                if parts:
                    self.check_asset(parts[0])

    def check_asset(self, reference: str):
        target = urlsplit(reference)
        if target.scheme or target.netloc or not target.path:
            return
        path = (self.root / unquote(target.path).lstrip("/")).resolve()
        if not path.is_relative_to(self.root) or not path.is_file():
            self.errors.append(f"line {self.getpos()[0]}: missing local image {reference}")


def main() -> int:
    parser = ProfileImages(ROOT)
    parser.feed((ROOT / "README.md").read_text(encoding="utf-8"))
    if parser.errors:
        print("\n".join(parser.errors))
        return 1
    print("Profile image references are present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
