"""Check the guides checkout on its own, even without a local main branch."""

import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
ZH = Path("translations/zh")
DOCS = {p.relative_to(ROOT) for p in ROOT.glob("*.md")}
TRANSLATIONS = {p.relative_to(ROOT) for p in (ROOT / ZH).rglob("*.md")}
MARKDOWN = MarkdownIt().enable("table")


def parse(path):
    return MARKDOWN.parse((ROOT / path).read_text(encoding="utf-8"))


def links(path):
    for block in parse(path):
        for item in block.children or []:
            if item.type not in ("link_open", "image"):
                continue
            url = urlsplit(item.attrGet("href") or item.attrGet("src"))
            if url.path and not url.scheme and not url.netloc:
                yield (path.parent / unquote(url.path)).as_posix()


def targets(path):
    return {(ROOT / p).resolve().relative_to(ROOT) for p in links(path)}


class GuideTests(unittest.TestCase):
    def test_local_links(self):
        for doc in sorted(DOCS | TRANSLATIONS):
            with self.subTest(document=str(doc)):
                for target in targets(doc):
                    self.assertTrue((ROOT / target).is_file(), f"Missing file: {target}")

    def test_indexes(self):
        self.assertIn(Path("global-shared-data.md"), DOCS)
        for base, other in ((Path("."), ZH), (ZH, Path("."))):
            index = base / "README.md"
            with self.subTest(document=str(index)):
                required = {base / p for p in DOCS if p.name != "AGENTS.md"}
                required.remove(index)
                required.add(other / "README.md")
                self.assertFalse(required - targets(index), "Incomplete guide index")

    def test_translations(self):
        pairs = {p: ZH / p for p in DOCS}
        pairs[Path("AGENTS.md")] = ZH / "AGENTS.zh.md"
        self.assertEqual(set(pairs.values()), TRANSLATIONS)
        for source, translated in pairs.items():
            with self.subTest(document=str(translated)):
                headings = [t.tag for t in parse(source) if t.type == "heading_open"]
                self.assertTrue(headings)
                self.assertEqual(headings, [t.tag for t in parse(translated) if t.type == "heading_open"])

    def test_instruction_files(self):
        self.assertIn(Path("AGENTS.md"), DOCS)
        reserved = {"agents.md", "agents.override.md", "skill.md"}
        for path in (ROOT / "translations").rglob("*"):
            self.assertNotIn(path.name.lower(), reserved, str(path))
