import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent

START_HERE = """---
name: start-here
description: Manual entry point only. Routes an idea, a bug, or an
unclear state to the next product step for the owner.
disable-model-invocation: true
---

# Start Here

Ask for nothing before looking. First read what is already present.

1. Classify what the owner brought.
6. Carry the owner's context into the next step. If the owner named
   a country, currency, industry rule, or regulated data, put it in
   the exact prompt.
7. End with one next step, its owner, and what done looks like.
"""

INSTALL = """# Install

Copy the skill folders you want into that project's skills directory.
Inside the extracted collection, each pack folder holds a `skills/`
folder, and each skill is one folder inside that, with a `SKILL.md`
file inside it.

First prompt: `Use start-here. I have an idea: [one or two sentences].`
"""


def skill_text(name, manual=False):
    extra = "disable-model-invocation: true\n" if manual else ""
    return ("---\nname: %s\ndescription: Helps a small team in any "
            "country do one clear job well, step by step, with plain "
            "checks before anything ships to real users.\n%s---\n\n"
            "# Skill\n\nBody text.\n" % (name, extra))


def make_collection(root, drop=None, extra_line=None, readme_line=None):
    """A tiny collection: 5 skills, 4 of them manual, in 3 packs."""
    root = Path(root)
    packs = {
        "product": [("start-here", None), ("propose", False)],
        "ai-shipping": [("ship-check", True)],
        "agent-harness": [("handover", True), ("retro", True)],
    }
    for pack, skills in packs.items():
        (root / pack / "skills").mkdir(parents=True)
        (root / pack / "README.md").write_text("# Pack\n\nPlain.\n")
        plugin = root / pack / ".claude-plugin"
        plugin.mkdir()
        (plugin / "plugin.json").write_text(
            '{"name": "%s", "version": "0.1.0", '
            '"description": "A pack for any small team."}' % pack)
        for name, manual in skills:
            if name == drop:
                continue
            folder = root / pack / "skills" / name
            folder.mkdir()
            text = START_HERE if name == "start-here" else skill_text(name, manual)
            if extra_line and name == "propose":
                text += "\n" + extra_line + "\n"
            (folder / "SKILL.md").write_text(text)
    if readme_line:
        (root / "README.md").write_text("# Collection\n\n" + readme_line + "\n")
    (root / "docs").mkdir()
    (root / "docs" / "INSTALL.md").write_text(INSTALL)
    (root / "tools").mkdir()
    for tool in ("doctor.py", "validate.py"):
        shutil.copy(TOOLS / tool, root / "tools" / tool)
    return root


def run_check(collection, expect=5):
    return subprocess.run(
        [sys.executable, str(TOOLS / "fresh_install_check.py"),
         str(collection), "--expect-skills", str(expect)],
        capture_output=True, text=True, timeout=120)


class FreshInstallCheckTests(unittest.TestCase):
    def test_clean_fixture_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check(make_collection(tmp))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SUMMARY PASS", result.stdout)
            self.assertIn("5 skill folders installed", result.stdout)

    def test_missing_skill_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check(make_collection(tmp, drop="propose"))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("SUMMARY FAIL", result.stdout)
            self.assertIn("expected 5 skill folders", result.stdout)

    def test_forbidden_name_outside_owner_spots_fails(self):
        # Built from fragments so this test file itself stays clean
        # under the same name scan it exercises.
        term = "Jar" + "vis"
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check(make_collection(
                tmp, extra_line="Ask %s to run this step." % term))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("forbidden name", result.stdout)

    def test_readme_repository_slug_passes(self):
        # Built from fragments so this test file itself stays clean
        # under the same name scan it exercises.
        handle = "Arch" + "ibong" + "HQ"
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check(make_collection(
                tmp,
                readme_line="Install from %s/product-management-pilot."
                            % handle))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SUMMARY PASS", result.stdout)

    def test_readme_handle_without_slug_fails(self):
        handle = "Arch" + "ibong" + "HQ"
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check(make_collection(
                tmp, readme_line="Built by %s for owners." % handle))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("forbidden name", result.stdout)

    def test_readme_slug_does_not_cover_owner_name(self):
        handle = "Arch" + "ibong" + "HQ"
        first = "Pet" + "er"
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check(make_collection(
                tmp,
                readme_line="%s ships %s/product-management-pilot."
                            % (first, handle)))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("forbidden name", result.stdout)

    def test_absolute_build_path_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_check(make_collection(
                tmp, extra_line="Files live in /ho" + "me/someone/work/app."))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("absolute path", result.stdout)


if __name__ == "__main__":
    unittest.main()
