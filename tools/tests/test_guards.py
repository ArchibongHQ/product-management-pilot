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


class GuardTests(unittest.TestCase):
    BAD = [
        "rm -rf /",
        "rm -rf ~",
        "git push --force origin main",
        "git push origin master --force",
        "psql -c 'drop table users'",
        "mysql -e 'DROP DATABASE shop'",
        "cat .env",
        "grep SECRET .env",
        "echo $API_KEY",
        "printenv | sort",
        "deploy to production now",
    ]
    CLEAN = [
        "ls -la",
        "git push origin feature/menu-prices",
        "cat .env.example",
        "python3 -m unittest",
        "rm -rf build/tmp-cache",
        "deploy to staging",
    ]

    def test_bad_commands_block(self):
        for command in self.BAD:
            with self.subTest(command=command):
                result = run("guard_one_way_doors.py", command)
                self.assertEqual(result.returncode, 2, command)
                self.assertIn("BLOCKED", result.stderr)

    def test_clean_commands_pass(self):
        for command in self.CLEAN:
            with self.subTest(command=command):
                result = run("guard_one_way_doors.py", command)
                self.assertEqual(result.returncode, 0, command + result.stderr)

    def test_hook_json_on_stdin(self):
        payload = json.dumps({"tool_input": {"command": "rm -rf /"}})
        result = run("guard_one_way_doors.py", input=payload)
        self.assertEqual(result.returncode, 2)

    def test_gate_file_allows_production_deploy(self):
        with tempfile.TemporaryDirectory() as tmp:
            gate = Path(tmp) / ".release-gate"
            blocked = run("guard_one_way_doors.py", "--gate-file", str(gate),
                          "deploy to production")
            self.assertEqual(blocked.returncode, 2)
            gate.write_text("cleared by owner\n")
            allowed = run("guard_one_way_doors.py", "--gate-file", str(gate),
                          "deploy to production")
            self.assertEqual(allowed.returncode, 0, allowed.stderr)


class IdentityTests(unittest.TestCase):
    def make_repo(self, tmp, name="Ana Souza", email="ana@example.pt"):
        subprocess.run(["git", "init", "-q", tmp], check=True)
        subprocess.run(["git", "-C", tmp, "config", "user.name", name], check=True)
        subprocess.run(["git", "-C", tmp, "config", "user.email", email], check=True)

    def test_match_and_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.make_repo(tmp)
            ok = run("block_wrong_identity.py", "--repo", tmp,
                     "--name", "Ana Souza", "--email", "ana@example.pt",
                     input="")
            self.assertEqual(ok.returncode, 0, ok.stderr)
            bad = run("block_wrong_identity.py", "--repo", tmp,
                      "--name", "Someone Else", "--email", "x@example.com",
                      input="")
            self.assertEqual(bad.returncode, 2)
            self.assertIn("wrong git identity", bad.stderr)

    def test_no_expected_identity_is_loud(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.make_repo(tmp)
            result = run("block_wrong_identity.py", "--repo", tmp, input="",
                         env={"PATH": "/usr/bin:/bin"})
            self.assertEqual(result.returncode, 3)


class CheckerTests(unittest.TestCase):
    def test_contrast_known_values(self):
        result = run("contrast.py", "#000000", "#ffffff")
        self.assertEqual(result.returncode, 0)
        self.assertIn("21.00 to 1", result.stdout)
        same = run("contrast.py", "#777777", "#777777", "--require", "aa-normal")
        self.assertEqual(same.returncode, 1)
        self.assertIn("1.00 to 1", same.stdout)

    def test_budgets_and_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "guide.md").write_text("# Guide\n")
            doc = Path(tmp) / "AGENTS.md"
            doc.write_text("Read [guide](guide.md) and `guide.md` first.\n")
            ok = run("check_budgets.py", str(doc), "--max-words", "50")
            self.assertEqual(ok.returncode, 0, ok.stdout)
            doc.write_text("Read [missing](nope.md) now please today.\n")
            bad = run("check_budgets.py", str(doc), "--max-words", "2")
            self.assertEqual(bad.returncode, 1)
            self.assertIn("does not exist", bad.stdout)
            self.assertIn("over budget", bad.stdout)

    def test_windows_probe(self):
        clean = run("windows_probe.py", "python tools/check.py --fast")
        self.assertEqual(clean.returncode, 0, clean.stdout)
        traps = run("windows_probe.py",
                    "cat C:\\Users\\Ana Souza\\notes.txt && echo $HOME %PATH%")
        self.assertEqual(traps.returncode, 1)
        self.assertIn("TRAP", traps.stdout)

    def test_windows_probe_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "script.sh"
            path.write_bytes(b"\xef\xbb\xbfecho hi\r\n")
            result = run("windows_probe.py", "--file", str(path))
            self.assertEqual(result.returncode, 1)
            self.assertIn("byte order mark", result.stdout)
            self.assertIn("CRLF", result.stdout)


if __name__ == "__main__":
    unittest.main()
