#!/usr/bin/env python3
"""Scan code for defect classes a quick read tends to miss.

Heuristic, line based, no network. Each hit names the class and
the place so a reviewer can confirm or dismiss it with evidence.
Classes: money computed in floating point, naive local time,
secrets written to logs, payment webhooks with no signature
check in the file, charge retries with no idempotency key, and
account deletion with no mention of the records left behind.

A clean scan proves none of these patterns is present. It does
not prove the code is correct. Review still hunts the classes
this script cannot see: auth boundaries, migration rollback,
silent data loss on partial failure.

Exit codes: 0 clean, 1 hits found, 2 bad usage.
"""
import re
import sys
from pathlib import Path

SUFFIXES = (".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".rb", ".go",
            ".php", ".java")
RULES = (
    ("money-rounding", re.compile(
        r"\bfloat\s*\([^)]*(price|amount|total|cost|fee|balance)", re.I),
     "money in floating point rounds silently; use integer minor "
     "units or a decimal type"),
    ("timezone", re.compile(
        r"datetime\.(now|utcnow)\s*\(\s*\)|new Date\(\)\.toLocale"),
     "naive local time shifts at clock changes; store UTC, render "
     "local at the edge"),
    ("secret-in-log", re.compile(
        r"(log|print|console\.\w+)[^\n]*\b(token|password|secret|"
        r"api[_-]?key)\b", re.I),
     "a secret in a log is a secret shared with every log reader"),
)
FILE_RULES = (
    ("webhook-signature", re.compile(r"webhook", re.I),
     re.compile(r"signature|verify|hmac", re.I),
     "webhook handler with no signature check in the file: a "
     "forged event can mark work paid or done"),
    ("retry-idempotency", re.compile(
        r"for[^\n]*range|retry|attempt", re.I),
     re.compile(r"idempoten", re.I),
     "retry loop near a charge with no idempotency key can bill "
     "twice on a timeout"),
    ("delete-orphans", re.compile(
        r"delete_account|deleteAccount|delete_user|deleteUser"),
     re.compile(r"invoice|file|record|export|orphan|retention|"
                r"anonym", re.I),
     "account deletion with no mention of the records and files "
     "left behind, or a record of the request"),
)
CHARGE = re.compile(r"charge|payment|pay\b", re.I)


def scan(root):
    hits = []
    for path in sorted(Path(root).rglob("*")):
        if not path.is_file() or path.suffix not in SUFFIXES:
            continue
        if "node_modules" in path.parts or ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for number, line in enumerate(text.splitlines(), 1):
            for label, pattern, advice in RULES:
                if pattern.search(line):
                    hits.append("%s %s:%d %s" % (
                        label, path, number, advice))
        for label, trigger, guard, advice in FILE_RULES:
            if trigger.search(text) and not guard.search(text):
                if label == "retry-idempotency" and not CHARGE.search(text):
                    continue
                hits.append("%s %s %s" % (label, path, advice))
    return hits


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) != 1 or not Path(argv[0]).exists():
        print("usage: check_defect_classes.py <path>")
        return 2
    hits = scan(argv[0])
    for hit in hits:
        print("HIT " + hit)
    print("FAIL %d hit(s)" % len(hits) if hits else "PASS no hits")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
