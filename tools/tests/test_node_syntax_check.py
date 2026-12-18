import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent


def run(root):
    return subprocess.run(
        [sys.executable, str(TOOLS / "node_syntax_check.py"), str(root)],
        capture_output=True, text=True, timeout=120)


@unittest.skipUnless(shutil.which("node"), "node not on PATH")
class NodeSyntaxCheckTests(unittest.TestCase):
    def make_tree(self, files):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for name, body in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        return root

    def test_clean_mjs_and_cjs_pass(self):
        root = self.make_tree({
            "a/ok.mjs": "export const x = 1;\n",
            "b/ok.cjs": "module.exports = 1;\n",
            "b/ignored.js": "this is not valid (\n",
        })
        result = run(root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("2 file(s)", result.stdout)

    def test_bad_syntax_is_caught_and_named(self):
        root = self.make_tree({
            "good.mjs": "export const x = 1;\n",
            "nested/bad.cjs": "const = ;\n",
        })
        result = run(root)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("bad.cjs", result.stdout + result.stderr)

    def test_node_modules_and_git_are_skipped(self):
        root = self.make_tree({
            "node_modules/pkg/bad.mjs": "const = ;\n",
            ".git/bad.cjs": "const = ;\n",
            "ok.mjs": "export const x = 1;\n",
        })
        result = run(root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 file(s)", result.stdout)

    def test_missing_root_is_usage_error(self):
        result = run(Path(tempfile.gettempdir()) / "no-such-dir-pmp-check")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
