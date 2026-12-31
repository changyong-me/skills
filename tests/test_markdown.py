import unittest
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory


skills = run_path(str(Path(__file__).resolve().parents[1] / "scripts/skills.py"))


class MarkdownTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.source = Path(temp.name) / "SKILL.md"
        self.target = self.source.parent / "guide.md"

    def issues(self, path):
        return list(skills["check_document"](path))

    def test_fences_hide_links_and_headings(self):
        self.source.write_text("[Example](guide.md#sub-features) [After](guide.md#after)")
        self.target.write_text(
            "## Example _feature_ file\n"
            "````markdown\n```\n~~~\n## Sub-features\n[Hidden](bad.md)\n`````\n"
            "~~~\n[Hidden](bad.md)\n~~~~\n## After\n"
        )
        self.assertEqual(self.issues(self.target), [])
        (issue,) = self.issues(self.source)
        self.assertIn("line 1: missing heading guide.md#sub-features", issue)
        self.assertIn("#example-feature-file", issue)

    def test_visible_text_and_duplicate_ids(self):
        self.source.write_text(
            "## Example _feature_ file\n## Example feature file-1\n"
            "## **Example** [feature](#example-feature-file) file\n"
            "## Run `_my_tool_`\n"
            "[Again](#example-feature-file-2) [Code](#run-_my_tool_)\n"
            "[Missing](#example-feature-file-3)\n"
        )
        self.assertEqual(
            self.issues(self.source), ["line 6: missing heading #example-feature-file-3"]
        )

    def test_reference_names_dashes_and_links(self):
        reference = self.source.parent / "references/Bad.md"
        reference.parent.mkdir()
        reference.write_text(
            "```\n\u2014\n```\n`[Ignored](bad.md)` [label [v1] text](missing.md)", encoding="utf-8"
        )
        self.assertEqual(
            self.issues(reference),
            [
                "use a kebab-case reference filename",
                "line 2: remove the em dash",
                "line 4: missing link target missing.md",
            ],
        )
