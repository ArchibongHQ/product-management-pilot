import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent


def run(tool, *args, **kwargs):
    return subprocess.run([sys.executable, str(TOOLS / tool)] + list(args),
                          capture_output=True, text=True, timeout=60, **kwargs)


def load_wrapper():
    spec = importlib.util.spec_from_file_location(
        "review_wrapper", TOOLS / "review_wrapper.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SplitCommandTests(unittest.TestCase):
    def test_windows_paths_keep_backslashes(self):
        wrapper = load_wrapper()
        argv = wrapper.split_command(
            r"C:\tools\reviewer.exe --fast", windows=True)
        self.assertEqual(argv, [r"C:\tools\reviewer.exe", "--fast"])

    def test_windows_quoted_path_with_spaces(self):
        wrapper = load_wrapper()
        argv = wrapper.split_command(
            r'"C:\Program Files\reviewer.exe" -p', windows=True)
        self.assertEqual(argv, [r"C:\Program Files\reviewer.exe", "-p"])

    def test_posix_split_unchanged(self):
        wrapper = load_wrapper()
        argv = wrapper.split_command("some-reviewer --fast", windows=False)
        self.assertEqual(argv, ["some-reviewer", "--fast"])


class ReviewWrapperTests(unittest.TestCase):
    def make_brief(self, tmp):
        brief = Path(tmp) / "brief.md"
        brief.write_text("Review the menu pricing change. End with a verdict.\n")
        return brief

    def test_fake_reviewer_captures_verdict(self):
        with tempfile.TemporaryDirectory() as tmp:
            brief = self.make_brief(tmp)
            fake = Path(tmp) / "fake_reviewer.py"
            fake.write_text("import sys\nsys.stdin.read()\n"
                            "print('Looks sound.')\nprint('VERDICT: PASS')\n")
            out = Path(tmp) / "verdict.txt"
            result = run("review_wrapper.py", "--brief", str(brief),
                         "--out", str(out),
                         "--command", "%s %s" % (sys.executable, fake))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("VERDICT: PASS", out.read_text())

    def test_no_reviewer_fails_loudly(self):
        with tempfile.TemporaryDirectory() as tmp:
            brief = self.make_brief(tmp)
            result = run("review_wrapper.py", "--brief", str(brief),
                         "--out", str(Path(tmp) / "v.txt"),
                         "--reviewer", "pmp-no-such-tool-xyz")
            self.assertEqual(result.returncode, 3)
            self.assertIn("did not run", result.stderr)

    def test_dry_run_and_timeout_and_fail_verdict(self):
        with tempfile.TemporaryDirectory() as tmp:
            brief = self.make_brief(tmp)
            dry = run("review_wrapper.py", "--brief", str(brief),
                      "--out", str(Path(tmp) / "v.txt"), "--dry-run",
                      "--command", "some-reviewer --fast")
            self.assertEqual(dry.returncode, 0)
            self.assertIn("DRY RUN", dry.stdout)
            slow = Path(tmp) / "slow.py"
            slow.write_text("import time\ntime.sleep(5)\n")
            timed = run("review_wrapper.py", "--brief", str(brief),
                        "--out", str(Path(tmp) / "v.txt"), "--timeout", "1",
                        "--command", "%s %s" % (sys.executable, slow))
            self.assertEqual(timed.returncode, 4)
            failing = Path(tmp) / "failing.py"
            failing.write_text("print('VERDICT: FAIL')\n")
            verdict = run("review_wrapper.py", "--brief", str(brief),
                          "--out", str(Path(tmp) / "v.txt"),
                          "--fail-on-verdict",
                          "--command", "%s %s" % (sys.executable, failing))
            self.assertEqual(verdict.returncode, 1)


class NewcomerTests(unittest.TestCase):
    def test_plan_and_score(self):
        with tempfile.TemporaryDirectory() as tmp:
            screens = []
            for index in range(3):
                screen = Path(tmp) / ("screen-%d.png" % index)
                screen.write_bytes(b"not a real png, plan does not care")
                screens.append(str(screen))
            plan_path = Path(tmp) / "plan.json"
            result = run("newcomer_pass.py", "plan", "--screens", *screens,
                         "--out", str(plan_path))
            self.assertEqual(result.returncode, 0, result.stderr)
            plan = json.loads(plan_path.read_text())
            self.assertEqual(len(plan["turns"]), 3)
            self.assertIn("predict", plan["turns"][0])
            answers = Path(tmp) / "answers.json"
            answers.write_text(json.dumps({
                "answers": [
                    {"screen": screens[0], "prediction": "menu", "correct": True},
                    {"screen": screens[1], "prediction": "cart", "correct": False},
                    {"screen": screens[2], "prediction": "pay in euros",
                     "correct": True},
                ],
                "closing": {"what": "bakery ordering", "who": "regulars"},
            }))
            score_path = Path(tmp) / "score.json"
            scored = run("newcomer_pass.py", "score", "--plan", str(plan_path),
                         "--answers", str(answers), "--out", str(score_path))
            self.assertEqual(scored.returncode, 0, scored.stderr)
            self.assertEqual(json.loads(score_path.read_text())["percent"], 66.7)

    def test_missing_screen_and_tile_degrades(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = run("newcomer_pass.py", "plan", "--screens",
                          str(Path(tmp) / "nope.png"),
                          "--out", str(Path(tmp) / "plan.json"))
            self.assertEqual(missing.returncode, 1)
            screen = Path(tmp) / "a.png"
            screen.write_bytes(b"x")
            tile = run("newcomer_pass.py", "tile", "--screens", str(screen),
                       "--out", str(Path(tmp) / "sheet.png"))
            # Either Pillow tiles it, or the tool says plainly it cannot.
            self.assertIn(tile.returncode, (0, 1))
            self.assertTrue("Pillow" in tile.stdout or "Tiled" in tile.stdout
                            or tile.returncode == 1)


class ManifestAndSourceTests(unittest.TestCase):
    def test_mcp_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            good = Path(tmp) / "good.json"
            good.write_text(json.dumps({
                "name": "clinic-booking", "version": "1.2.3",
                "tools": [{"name": "book_visit",
                           "description": "Book a clinic visit in Toronto.",
                           "inputSchema": {"type": "object",
                                           "properties": {"day": {"type": "string"}},
                                           "required": ["day"]}}]}))
            self.assertEqual(run("check_mcp_package.py", str(good)).returncode, 0)
            bad = Path(tmp) / "bad.json"
            bad.write_text(json.dumps({
                "name": "Bad Name", "version": "soon",
                "tools": [{"name": "x", "inputSchema": {"type": "array",
                                                        "required": ["ghost"]}}]}))
            result = run("check_mcp_package.py", str(bad))
            self.assertEqual(result.returncode, 1)
            self.assertIn("description is missing", result.stdout)

    def test_sources_offline(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sources.json"
            path.write_text(json.dumps({"sources": [
                {"url": "https://example.com/report", "checked": "2026-12-01",
                 "title": "Bakery prices in Lisbon, euros"},
                {"url": "https://example.org/study", "checked": "2026-11-15"},
            ]}))
            ok = run("check_sources.py", str(path), "--today", "2026-12-18")
            self.assertEqual(ok.returncode, 0, ok.stdout)
            path.write_text(json.dumps([
                {"url": "not a url", "checked": "2020-01-01"},
                {"url": "https://example.com/future", "checked": "2027-01-01"},
            ]))
            bad = run("check_sources.py", str(path), "--today", "2026-12-18")
            self.assertEqual(bad.returncode, 1)
            self.assertIn("stale", bad.stdout)
            self.assertIn("future", bad.stdout)


if __name__ == "__main__":
    unittest.main()
