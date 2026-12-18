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


def make_pack(root, pack="bakery-ops", skills=None, manifest=True, readme=True):
    pack_dir = Path(root) / pack
    (pack_dir / "skills").mkdir(parents=True)
    if manifest:
        plugin = pack_dir / ".claude-plugin"
        plugin.mkdir()
        (plugin / "plugin.json").write_text(json.dumps({
            "name": pack, "version": "0.1.0",
            "description": "Tools for a small bakery team in Lisbon."}))
    if readme:
        (pack_dir / "README.md").write_text("# Pack\n\nPlain readme.\n")
    skills = skills or {
        "price-menu": "Prices a bakery menu in euros from ingredient costs, "
                      "waste rates, and target margin for each item sold.",
    }
    for name, description in skills.items():
        folder = pack_dir / "skills" / name
        folder.mkdir(parents=True)
        extra = ""
        if description.startswith("MANUAL:"):
            description = description[len("MANUAL:"):]
            extra = "disable-model-invocation: true\n"
        (folder / "SKILL.md").write_text(
            "---\nname: %s\ndescription: %s\n%s---\n\n# Skill\n\nBody text.\n"
            % (name, description, extra))
    return pack_dir


class ValidateTests(unittest.TestCase):
    def test_clean_pack_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_pack(tmp)
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("PASS", result.stdout)

    def test_copied_folder_install_passes_with_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp, manifest=False, readme=False)
            strict = run("validate.py", tmp)
            self.assertEqual(strict.returncode, 1)
            copied = run("validate.py", str(pack), "--copied")
            self.assertEqual(copied.returncode, 0, copied.stdout)
            doctor = run("doctor.py", str(pack), "--copied",
                         "--reviewer", "python3")
            self.assertEqual(doctor.returncode, 0, doctor.stdout)
            self.assertIn("copied-folder install", doctor.stdout)

    def test_manual_skill_flagged_not_counted(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_pack(tmp, skills={
                "open-shop": "MANUAL:Opens the shop checklist for the day "
                             "when the owner asks, covering till, ovens, "
                             "deliveries, and staffing gaps."})
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("MANUAL open-shop", result.stdout)
            self.assertIn("TOTAL always-carried description tokens: 0", result.stdout)

    def test_seeded_defects_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp, manifest=False, readme=False, skills={
                "short-one": "Too short.",
                "other-name": "Plans delivery routes for a Toronto clinic "
                              "courier team across winter traffic, fuel "
                              "costs, and patient time windows daily.",
            })
            # Rename one folder so name and folder disagree.
            (pack / "skills" / "other-name").rename(pack / "skills" / "renamed")
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 1)
            self.assertIn("no plugin.json", result.stdout)
            self.assertIn("no README.md", result.stdout)
            self.assertIn("description is 2 words", result.stdout)
            self.assertIn("does not match folder", result.stdout)

    def test_duplicate_names_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            desc = ("Tracks stock for a Nairobi hardware shop, counting "
                    "shelves, supplier lead times, and reorder points weekly.")
            make_pack(tmp, pack="pack-one", skills={"stock-count": desc})
            make_pack(tmp, pack="pack-two", skills={"stock-count": desc})
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 1)
            self.assertIn("duplicate skill name", result.stdout)

    def test_reference_outside_skill_folder_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            (pack / "references").mkdir()
            (pack / "references" / "profile.md").write_text("# Profile\n")
            skill = pack / "skills" / "price-menu" / "SKILL.md"
            skill.write_text(skill.read_text() +
                             "\nFull detail: `../../references/profile.md`.\n")
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("outside the skill folder", result.stdout)

    def test_reference_inside_skill_folder_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            refs = pack / "skills" / "price-menu" / "references"
            refs.mkdir()
            (refs / "profile.md").write_text("# Profile\n")
            skill = pack / "skills" / "price-menu" / "SKILL.md"
            skill.write_text(skill.read_text() +
                             "\nFull detail: `references/profile.md`.\n")
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 0, result.stdout)

    def test_missing_reference_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            skill = pack / "skills" / "price-menu" / "SKILL.md"
            skill.write_text(skill.read_text() +
                             "\nFull detail: `references/missing.md`.\n")
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("does not resolve", result.stdout)

    def test_codex_manifest_mismatch_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            codex = pack / ".codex-plugin"
            codex.mkdir()
            (codex / "plugin.json").write_text(json.dumps({
                "name": "wrong-name", "version": "0.1.0",
                "description": "Tools for a small bakery team.",
                "author": {"name": "Bakery Owner"},
                "interface": {"displayName": "Bakery Ops"},
                "skills": "./skills/"}))
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("codex plugin name", result.stdout)

    def test_codex_manifest_match_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            codex = pack / ".codex-plugin"
            codex.mkdir()
            (codex / "plugin.json").write_text(json.dumps({
                "name": "bakery-ops", "version": "0.1.0",
                "description": "Tools for a small bakery team.",
                "author": {"name": "Bakery Owner"},
                "interface": {"displayName": "Bakery Ops"},
                "skills": "./skills/"}))
            result = run("validate.py", tmp)
            self.assertEqual(result.returncode, 0, result.stdout)

    def test_dash_scan_is_opt_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            (pack / "README.md").write_text(
                "# Pack\n\nWait \u2014 really.\n", encoding="utf-8")
            off = run("validate.py", tmp)
            self.assertEqual(off.returncode, 0, off.stdout)
            on = run("validate.py", tmp, "--ban-dashes")
            self.assertEqual(on.returncode, 1)
            self.assertIn("banned dash", on.stdout)

    def test_forbidden_term_from_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            (pack / "README.md").write_text("# Pack\n\nAcme internal notes.\n")
            config = Path(tmp) / "pilot.config.json"
            config.write_text(json.dumps({"forbid": ["acme internal"]}))
            result = run("validate.py", tmp, "--config", str(config))
            self.assertEqual(result.returncode, 1)
            self.assertIn("forbidden term", result.stdout)


class TokenAndDoctorTests(unittest.TestCase):
    def test_token_cost_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_pack(tmp)
            ok = run("token_cost.py", tmp, "--budget", "2350")
            self.assertEqual(ok.returncode, 0, ok.stdout)
            self.assertIn("WITHIN BUDGET", ok.stdout)
            over = run("token_cost.py", tmp, "--budget", "1")
            self.assertEqual(over.returncode, 1)
            self.assertIn("OVER BUDGET", over.stdout)

    def test_doctor_warns_not_fails_on_missing_reviewer(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_pack(tmp)
            result = run("doctor.py", tmp, "--reviewer", "pmp-no-such-tool-xyz")
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("WARN", result.stdout)
            self.assertIn("platform", result.stdout)

    def test_doctor_fails_on_broken_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = make_pack(tmp)
            (pack / "broken.py").write_text("def nope(:\n")
            result = run("doctor.py", tmp, "--reviewer", "python3")
            self.assertEqual(result.returncode, 1)
            self.assertIn("does not compile", result.stdout)


class CollisionTests(unittest.TestCase):
    def test_overlap_and_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            left, right = Path(tmp) / "left", Path(tmp) / "right"
            desc = ("Writes release notes for a logistics app, grouping "
                    "fixes, features, and known issues for drivers.")
            make_pack(left, pack="pack-a", skills={"release-notes": desc})
            make_pack(right, pack="pack-b", skills={"changelog-writer": desc})
            result = run("trigger_collisions.py", str(left), str(right))
            self.assertEqual(result.returncode, 1)
            self.assertIn("COLLISION", result.stdout)
            make_pack(right, pack="pack-c", skills={"release-notes": desc})
            dup = run("trigger_collisions.py", str(left), str(right))
            self.assertEqual(dup.returncode, 1)
            self.assertIn("duplicate skill name", dup.stdout)

    def test_distinct_skills_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            left, right = Path(tmp) / "left", Path(tmp) / "right"
            make_pack(left, pack="pack-a", skills={
                "menu-pricing": "Prices bakery menus in euros from costs, "
                                "waste, and margin targets per item."})
            make_pack(right, pack="pack-b", skills={
                "route-planning": "Plans courier routes across Toronto "
                                  "winter traffic for clinic deliveries."})
            result = run("trigger_collisions.py", str(left), str(right))
            self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
