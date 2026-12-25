import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="skill test ")
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(ROOT / "install.py"), *args],
                                cwd=self.project, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if ok else 1, result.stderr)

    def test_shared(self):
        for agent in ("shared", "codex", "antigravity", "gemini", "copilot"):
            self.cli("--project", ".", "--agent", agent)
        self.cli("--project", ".", "--check")
        skill = self.project / ".agents/skills/replica"
        subprocess.run([sys.executable, str(skill / "scripts/contrast.py"),
                        str(skill / "assets/tokens.json")], check=True, capture_output=True)

    def test_claude(self):
        self.cli("--project", ".", "--agent", "claude")
        self.assertTrue((self.project / ".claude/skills/replica/SKILL.md").exists())

    def test_missing(self):
        self.cli("--project", ".", "--check", ok=False)
        self.cli("--project", "missing", ok=False)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_keep_customization(self):
        self.cli("--dest", "custom")
        path = self.project / "custom/replica/SKILL.md"
        path.write_text("my version")
        self.cli("--dest", "custom", ok=False)
        self.assertEqual(path.read_text(), "my version")
