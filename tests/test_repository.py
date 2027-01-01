"""Offline checks for The Seed's documentation and bootstrap inputs."""

import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
ZH = Path("translations/zh")
TRANSLATED_NAMES = {"AGENTS.md": "AGENTS.zh.md", "SKILL.md": "SKILL.zh.md"}
SKILLS = {"manage-agent", "manage-machine", "manage-workspace", "upgrade", "uninstall"}
GUIDES = {Path(name) for name in ("README.md", "specification.md", "bootstrap.md")}
MARKDOWN = MarkdownIt().enable("table")


def translation(path):
    return ZH / path.with_name(TRANSLATED_NAMES.get(path.name, path.name))


def tokens(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    if path.name in ("SKILL.md", "SKILL.zh.md"):
        text = text.partition("\n---\n")[2]
    return MARKDOWN.parse(text)


def outline(path):
    return [t.tag for t in tokens(path) if t.type == "heading_open"]


def local_links(path):
    for block in tokens(path):
        for token in block.children or []:
            if token.type not in ("link_open", "image"):
                continue
            url = urlsplit(token.attrGet("href") or token.attrGet("src"))
            if url.scheme or url.netloc or not url.path:
                continue
            target = (ROOT / path.parent / unquote(url.path)).resolve()
            yield target.relative_to(ROOT)


class RepositoryTests(unittest.TestCase):
    def test_local_links(self):
        patterns = ("*.md", "skills/**/*.md", "translations/**/*.md")
        for file in sorted(f for pattern in patterns for f in ROOT.glob(pattern)):
            path = file.relative_to(ROOT)
            with self.subTest(document=str(path)):
                for target in local_links(path):
                    self.assertTrue((ROOT / target).exists(), f"Missing target: {target}")

    def test_agent_entry(self):
        links = set(local_links(Path("AGENTS.md")))
        missing = GUIDES - links
        translated = {p for p in links if p.is_relative_to("translations")}
        self.assertFalse(missing, f"AGENTS.md missing English guides: {missing}")
        self.assertFalse(translated, f"AGENTS.md points to translations: {translated}")

    def test_translations_are_not_agent_instructions(self):
        reserved = {"agents.md", "agents.override.md", "skill.md"}
        conflicts = [p.relative_to(ROOT) for p in (ROOT / "translations").rglob("*")
                     if p.name.lower() in reserved]
        self.assertFalse(conflicts, f"Instruction filenames in translations: {conflicts}")
        self.assertIn(Path("AGENTS.md"), local_links(translation(Path("AGENTS.md"))))

    def test_bootstrap_sources(self):
        # A translated skills/ directory also exists. Only the originals are installed.
        for base in (Path("."), ZH):
            guide = base / "bootstrap.md"
            with self.subTest(document=str(guide)):
                links = set(local_links(guide))
                self.assertIn(base / "specification.md", links)
                self.assertIn(Path("LICENSE"), links)
                self.assertEqual({p for p in links if p.name == "skills"}, {Path("skills")})

    def test_readme_navigation(self):
        guides = {Path("AGENTS.md"), Path("specification.md"), Path("bootstrap.md")}
        guides.update(Path("skills") / name / "SKILL.md" for name in SKILLS)
        for base, other in ((Path("."), ZH), (ZH, Path("."))):
            readme = base / "README.md"
            with self.subTest(document=str(readme)):
                expected = {other / "README.md"}
                expected.update(translation(p) if base == ZH else p for p in guides)
                missing = expected - set(local_links(readme))
                self.assertFalse(missing, f"Missing links: {missing}")

    def test_translation_coverage(self):
        originals = GUIDES | {Path("AGENTS.md")}
        originals.update(p.relative_to(ROOT) for p in (ROOT / "skills").rglob("*.md"))
        translated = {p.relative_to(ROOT) for p in (ROOT / ZH).rglob("*.md")}
        self.assertEqual({translation(p) for p in originals}, translated)
        for path in sorted(originals):
            with self.subTest(document=str(translation(path))):
                # Compare section levels without constraining translated wording.
                self.assertTrue(outline(path), f"No headings in {path}")
                self.assertEqual(outline(path), outline(translation(path)))

    def test_skill_templates(self):
        for base in (Path("skills"), ZH / "skills"):
            folders = {p.name for p in (ROOT / base).iterdir() if p.is_dir()}
            self.assertEqual(folders, SKILLS, str(base))
            for name in sorted(SKILLS):
                path = Path("skills") / name / "SKILL.md"
                if base == ZH / "skills":
                    path = translation(path)
                with self.subTest(document=str(path)):
                    text = (ROOT / path).read_text(encoding="utf-8")
                    header, end, body = text.partition("\n---\n")
                    self.assertTrue(header.startswith("---\n") and end, "Invalid front matter")
                    data = yaml.safe_load(header)
                    self.assertIsInstance(data, dict)
                    self.assertEqual(data.get("name"), name)
                    self.assertIsInstance(data.get("description"), str)
                    self.assertTrue(data["description"].strip(), "Empty description")
                    self.assertTrue(body.strip(), "Empty Skill body")
