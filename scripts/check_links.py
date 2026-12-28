"""Fail if index.html points to a missing file or page section."""
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("src", "href") and value:
                self.links.append(value)
            elif name == "id":
                self.ids.add(value)


parser = LinkCollector()
parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))

broken = []
for link in parser.links:
    if link.startswith("#"):
        if link[1:] not in parser.ids:
            broken.append(link)
    elif "://" not in link and not link.startswith("mailto:"):
        if not (ROOT / link).is_file():
            broken.append(link)

if broken:
    print("Broken links:", ", ".join(broken))
    sys.exit(1)
print(f"All {len(parser.links)} links are fine.")
