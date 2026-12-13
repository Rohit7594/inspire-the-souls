"""Check links as file:// URLs. A web server can mask links to directories."""

from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent


class Links(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.hrefs = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get("href")
        if tag == "a" and href:
            self.hrefs.append(href)


class NavigationTest(unittest.TestCase):
    def test_local_links_open_files(self):
        for page in ROOT.rglob("*.html"):
            for href in Links(page.read_text(encoding="utf-8")).hrefs:
                url = urlsplit(href)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(page=page.relative_to(ROOT), href=href):
                    self.assertTrue((page.parent / unquote(url.path)).is_file())

    def test_shared_journal_link(self):
        # The desktop menu, phone menu and footer all use this template.
        shared = (ROOT / "assets/js/shared.js").read_text(encoding="utf-8")
        self.assertIn("${ROOT}blogs/crystal-chronicles/index.html", Links(shared).hrefs)


if __name__ == "__main__":
    unittest.main()
