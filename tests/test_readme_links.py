"""Validate local links and images in the public profile, without network access."""

from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
import unittest


ROOT = Path(__file__).resolve().parents[1]


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for name in ("href", "src"):
            if attrs.get(name):
                self.urls.append(attrs[name])
        if attrs.get("srcset"):
            self.urls.extend(
                candidate.split()[0]
                for candidate in attrs["srcset"].split(",")
                if candidate.strip()
            )


def invalid_local_references(root, html):
    parser = References()
    parser.feed(html)
    invalid = []
    for url in parser.urls:
        parts = urlsplit(url)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        path = (root / unquote(parts.path).lstrip("/")).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            invalid.append(url)
    return invalid


class ReadmeLinkTests(unittest.TestCase):
    def test_profile_local_assets_and_documents_exist(self):
        self.assertEqual(invalid_local_references(ROOT, (ROOT / "README.md").read_text()), [])

    def test_missing_src_href_and_srcset_are_detected(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "ok.svg").touch()
            html = '<a href="docs/missing.md"><img src="ok.svg"></a><source srcset="missing.svg 1x, ok.svg 2x"><img src="missing.png">'
            self.assertEqual(invalid_local_references(root, html), ["docs/missing.md", "missing.svg", "missing.png"])

    def test_external_links_skipped_and_traversal_rejected(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            html = '<a href="https://example.com/no-request">external</a><a href="#section">anchor</a><a href="../outside.md">outside</a>'
            self.assertEqual(invalid_local_references(root, html), ["../outside.md"])


if __name__ == "__main__":
    unittest.main()
