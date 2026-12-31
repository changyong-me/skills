import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
MAINTENANCE = Path(".agents/skills/maintain-skills")
COMPARE = MAINTENANCE / "scripts/changes.py"


class SourceTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for path in (COMPARE, Path("scripts/skills.py")):
            (self.root / path).parent.mkdir(parents=True)
            shutil.copyfile(ROOT / path, self.root / path)
        self.env = dict(os.environ, GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_GLOBAL=os.devnull)

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, *args], cwd=self.root, env=self.env, capture_output=True, text=True
        )

    def test_duplicate_names_identify_both_paths_before_sync_or_comparison(self):
        for category in ("one", "two"):
            path = self.root / "skills" / category / "sample"
            path.mkdir(parents=True)
            (path / "SKILL.md").touch()
        commands = [(COMPARE, "sample"), ("scripts/skills.py", "sync"), ("scripts/skills.py", "check")]
        for command in commands:
            with self.subTest(command=command):
                result = self.cli(*command)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("one/sample", result.stderr)
                self.assertIn("two/sample", result.stderr)

    def test_bad_sources_leave_other_comparisons_available(self):
        upstream = self.root / "upstream"
        upstream.mkdir()

        def git(*args):
            return subprocess.check_output(["git", *args], cwd=upstream, env=self.env, text=True).strip()

        git("init", "--quiet")
        git("config", "user.name", "Test")
        git("config", "user.email", "test@example.org")
        (upstream / "guide.md").write_text("before\n")
        git("add", "guide.md")
        git("commit", "-qm", "before")
        pin = git("rev-parse", "HEAD")
        (upstream / "guide.md").write_text("after\n")
        git("commit", "-qam", "after")
        self.env.update(
            GIT_CONFIG_COUNT="1",
            GIT_CONFIG_KEY_0=f"url.{upstream.as_uri()}.insteadOf",
            GIT_CONFIG_VALUE_0="https://github.com/example/repo.git",
        )
        maps = self.root / MAINTENANCE / "references/demo"
        maps.mkdir(parents=True)
        for name, sha, path in [
            ("bad-path", pin, "missing.md"),
            ("bad-pin", "0" * 40, "guide.md"),
            ("valid", pin, "guide.md"),
        ]:
            skill = self.root / "skills/demo" / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").touch()
            (maps / f"{name}.md").write_text(
                f"# {name}\n\n## Sources\n\n"
                f"[example/repo](https://github.com/example/repo/tree/{sha})\n\n- `{path}`\n"
            )
        result = self.cli(COMPARE)
        self.assertEqual(result.returncode, 1)
        self.assertIn("bad-path.md", result.stderr)
        self.assertIn("missing.md", result.stderr)
        self.assertIn("bad-pin.md", result.stderr)
        self.assertIn("valid.md", result.stdout)
        self.assertIn("+after", result.stdout)
        self.assertEqual(self.cli(COMPARE, "valid").returncode, 0)
