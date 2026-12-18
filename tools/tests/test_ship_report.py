import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent

CLEAN = """# Ship check: bakery till app

Verdict: not ready to charge strangers. Two blockers below.

Skills loaded: ship-check, document-app, static-audit
Skills not loaded: release-gate (no release candidate yet)

## Decisions for the owner

- Rotate the database key this week. Default if silent: treat the
  key as live and block charging until rotation is proven.
- Approve server-side totals before charging. Default: block.

## Findings

- Critical, observed: a database key sits in config/production.py.
  Whether it is live is unknown from the supplied copy. Treat it
  as live until the owner proves it was rotated.
  Fix: rotate the key and move it to the secret store.
  Test: a scan of the repo finds no key, and the old key is refused.
- High, inferred: invoice totals can be set by the browser, if the
  server trusts the posted total as the code suggests.
  Fix: recompute totals on the server from stored line items.
  Test: a posted total that disagrees is rejected or corrected.
- Medium, unknown: backups may not restore. No restore record was
  supplied, so this cannot be proven either way from the copy.

## Owner questions

- Has the key ever been shared outside the team? Default: assume
  yes and rotate either way.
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

    def test_verdict_must_lead(self):
        text = CLEAN.replace("Verdict: not ready to charge strangers. "
                             "Two blockers below.\n\n", "")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("verdict", result.stdout.lower())

    def test_decisions_before_findings(self):
        head, rest = CLEAN.split("## Decisions for the owner", 1)
        decisions, findings = rest.split("## Findings", 1)
        text = (head + "## Findings" + findings.split(
            "## Owner questions")[0]
            + "## Decisions for the owner" + decisions)
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("decisions", result.stdout.lower())

    def test_blocker_without_fix_and_test_caught(self):
        text = CLEAN.replace(
            "  Fix: rotate the key and move it to the secret store.\n"
            "  Test: a scan of the repo finds no key, and the old key "
            "is refused.\n", "")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("fix", result.stdout.lower())

    def test_too_many_owner_questions_caught(self):
        extra = "".join(
            "- Question %d? Default: proceed.\n" % n for n in range(6))
        result = self.check(CLEAN + extra)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("owner questions", result.stdout.lower())

    def test_question_without_default_caught(self):
        text = CLEAN.replace(
            "- Has the key ever been shared outside the team? Default: "
            "assume\n  yes and rotate either way.",
            "- Has the key ever been shared outside the team?")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("default", result.stdout.lower())

    def test_at_cap_three_owner_questions_passes(self):
        extra = "".join(
            "- Question %d for the owner? Default: proceed.\n" % n
            for n in range(2))
        result = self.check(CLEAN + extra)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_over_cap_four_owner_questions_caught(self):
        extra = "".join(
            "- Question %d for the owner? Default: proceed.\n" % n
            for n in range(3))
        result = self.check(CLEAN + extra)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("max 3", result.stdout)

    def test_interleaved_question_before_decisions_caught(self):
        text = CLEAN.replace(
            "## Decisions for the owner",
            "- Owner, should charging wait for rotation? Default: yes.\n\n"
            "## Decisions for the owner")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("before the decisions", result.stdout)

    def test_question_in_findings_counts_toward_cap(self):
        text = CLEAN.replace(
            "## Owner questions",
            "- Medium, unknown: owner, are backups tested? Default: "
            "assume not.\n\n## Owner questions")
        extra = "".join(
            "- Question %d for the owner? Default: proceed.\n" % n
            for n in range(2))
        result = self.check(text + extra)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("max 3", result.stdout)

    def test_conditional_stated_as_certain_caught(self):
        text = CLEAN.replace(
            "Whether it is live is unknown from the supplied copy. "
            "Treat it\n  as live until the owner proves it was rotated.",
            "It is a live production key and attackers have it.")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("conditional", result.stdout)


PACKAGE = """# Stakeholder update

Done: checkout totals now recompute on the server.
Running: the release candidate check.
Pending: owner sign-off, with the default applied below.

---

## Assumptions applied

- Assumption: the launch date stays as last stated, because no
  newer date is in the record. Default applied in the draft.
- Assumption: the plain voice profile applies. Default applied
  and stated here, not asked.
"""


class WritingPackageTests(unittest.TestCase):
    def check(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "package.md"
            report.write_text(text)
            return run(str(report), "--writing-package")

    def test_clean_package_passes(self):
        result = self.check(PACKAGE)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("PASS", result.stdout)

    def test_owner_question_inside_sendable_caught(self):
        text = PACKAGE.replace(
            "Pending: owner sign-off, with the default applied below.",
            "Owner, should launch wait for sign-off?")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("sendable", result.stdout)

    def test_over_cap_assumptions_caught(self):
        extra = "".join(
            "- Assumption %d applied as the default.\n" % n
            for n in range(2))
        result = self.check(PACKAGE + extra)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("max 3", result.stdout)

    def test_assumption_phrased_as_question_caught(self):
        text = PACKAGE.replace(
            "- Assumption: the plain voice profile applies. Default applied\n"
            "  and stated here, not asked.",
            "- Which voice profile should apply? Default: plain.")
        result = self.check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("assumption", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
