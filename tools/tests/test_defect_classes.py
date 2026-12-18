import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent

SEEDED = {
    "money.py": "total = float(price) * quantity\n",
    "times.py": "from datetime import datetime\nstamp = datetime.now()\n",
    "logs.py": "logger.info('login token=%s', token)\n",
    "hook.py": "def webhook(event):\n    mark_paid(event['invoice'])\n",
    "retry.py": "def charge():\n    for attempt in range(3):\n"
                "        gateway.charge(card, amount)\n",
    "delete.py": "def delete_account(user):\n    db.delete(user)\n",
}
CLEAN = {
    "money.py": "from decimal import Decimal\n"
                "total = Decimal(price) * quantity\n",
    "times.py": "from datetime import datetime, timezone\n"
                "stamp = datetime.now(timezone.utc)\n",
    "logs.py": "logger.info('login ok user=%s', user_id)\n",
    "hook.py": "def webhook(event, signature):\n"
               "    verify_signature(event, signature)\n"
               "    mark_paid(event['invoice'])\n",
    "retry.py": "def charge(key):\n    gateway.charge(card, amount, "
                "idempotency_key=key)\n",
}


def run(root):
    return subprocess.run(
        [sys.executable, str(TOOLS / "check_defect_classes.py"), str(root)],
        capture_output=True, text=True, timeout=60)


class DefectClassTests(unittest.TestCase):
    def scan(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                Path(tmp, name).write_text(text)
            return run(tmp)

    def test_seeded_classes_caught(self):
        result = self.scan(SEEDED)
        self.assertEqual(result.returncode, 1, result.stdout)
        for label in ("money-rounding", "timezone", "secret-in-log",
                      "webhook-signature", "retry-idempotency",
                      "delete-orphans"):
            self.assertIn(label, result.stdout)

    def test_clean_fixture_passes(self):
        result = self.scan(CLEAN)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
