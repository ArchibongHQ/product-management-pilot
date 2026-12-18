import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent

CLEAN = """# Ship check: bakery till app

Skills loaded: ship-check, document-app, static-audit
Skills not loaded: release-gate (no release candidate yet)

## Findings

- Critical, observed: a database key sits in config/production.py.
  Whether it is live is unknown from the supplied copy. Treat it
  as live until the owner proves it was rotated.
- High, inferred: invoice totals can be set by the browser, if the
  server trusts the posted total as the code suggests.
- Medium, unknown: backups may not restore. No restore record was
  supplied, so this cannot be proven either way from the copy.
"""


def run(*args):
    return subprocess.run(
        [sys.executable, str(TOOLS / "check_ship_report.py")] + list(args),
        capture_output=True, text=True, timeout=60)


class ShipReportTests(unittest.TestCase):
    def check(self, text, *args):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.md"
            report.write_text(text)
            return run(str(report), *args)

    def test_clean_report_passes(self):
        result = self.check(CLEAN)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("PASS", result.stdout)

    def test_routing_budget_caught(self):
        many = ", ".join("skill-%02d" % n for n in range(18))
        text = CLEAN.replace(
            "Skills loaded: ship-check, document-app, static-audit",
            "Skills loaded: " + many)
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("routing budget", result.stdout)

    def test_missing_loaded_line_caught(self):
        text = CLEAN.replace(
            "Skills loaded: ship-check, document-app, static-audit\n", "")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("Skills loaded", result.stdout)

    def test_unlabelled_finding_caught(self):
        text = CLEAN.replace("Critical, observed:", "Critical:")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("certainty", result.stdout)

    def test_conditional_stated_as_certain_caught(self):
        text = CLEAN.replace(
            "Whether it is live is unknown from the supplied copy. "
            "Treat it\n  as live until the owner proves it was rotated.",
            "It is a live production key and attackers have it.")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("conditional", result.stdout)


if __name__ == "__main__":
    unittest.main()
