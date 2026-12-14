import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "startup-lens"


class SkillPackageTest(unittest.TestCase):
    def test_frontmatter(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        fields = dict(re.findall(r"^([a-z]+):\s*(.+)$", text.split("---", 2)[1], re.M))
        self.assertEqual(fields["name"], SKILL.name)
        self.assertLessEqual(len(fields["name"]), 64)
        self.assertTrue(0 < len(fields["description"].strip('"')) <= 1024)

    def test_all_declared_references_exist(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        refs = set(re.findall(r"references/[\w-]+\.md", text))
        self.assertEqual(refs, {str(p.relative_to(SKILL).as_posix()) for p in (SKILL / "references").glob("*.md")})
        self.assertTrue(refs)

    def test_project_install_layout(self):
        with tempfile.TemporaryDirectory(prefix="startup lens ") as tmp:
            for root in (".agents", ".claude"):
                target = Path(tmp) / root / "skills" / SKILL.name
                target.mkdir(parents=True)
                if shutil.which("powershell") and os.name == "nt":
                    command = r"""
$ErrorActionPreference = 'Stop'
Copy-Item -Path (Join-Path $env:STARTUP_TEST_SOURCE '*') -Destination $env:STARTUP_TEST_TARGET -Recurse -Force
"""
                    env = dict(os.environ, STARTUP_TEST_SOURCE=str(SKILL), STARTUP_TEST_TARGET=str(target))
                    subprocess.run(["powershell", "-NoProfile", "-Command", command], env=env, check=True)
                elif shutil.which("cp"):
                    subprocess.run(["cp", "-R", str(SKILL) + "/.", str(target)], check=True)
                else:
                    self.fail("no supported copy command for install smoke test")
                for source in SKILL.rglob("*.md"):
                    self.assertEqual((target / source.relative_to(SKILL)).read_bytes(), source.read_bytes())
                self.assertFalse((target / SKILL.name).exists())


if __name__ == "__main__":
    unittest.main()
