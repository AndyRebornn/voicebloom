"""Check the generated public pages without requesting release assets."""
from html.parser import HTMLParser
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
generator = runpy.run_path(str(root / "site/generate.py"))
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.lang = set(), [], None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a: self.ids.add(a["id"])
        if tag == "a": self.links.append(a.get("href", ""))
        if tag == "html": self.lang = a.get("lang")

for lang, text in generator["TEXT"].items():
    html = (root / text["file"]).read_text()
    assert html == generator["page"](lang)
    page = Page()
    page.feed(html)
    assert page.lang == lang and {"downloads","practice","install"} <= page.ids
    assert all(link[1:] in page.ids for link in page.links if link.startswith("#"))
    assert len([link for link in page.links if "/download/" in link]) == 3
    assert any("Voice-Bloom-Windows-Setup-x64.exe" in link for link in page.links)
    assert any("Voice-Bloom-Mac.zip" in link for link in page.links)
    assert any("VoiceBloom-Android-test.apk" in link for link in page.links)
print("PASS generated English and Slovak pages, navigation and downloads.")
