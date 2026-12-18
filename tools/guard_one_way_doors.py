#!/usr/bin/env python3
"""Hook guard: block one-way-door commands before they run.

Reads a command from argv, or hook JSON on stdin in any of these
shapes: {"tool_input": {"command": "..."}}, {"command": "..."},
or plain text. A production deploy needs a gate file to exist.

Exit codes: 0 allow, 2 block with a reason on stderr.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

RULES = [
    (r"\brm\s+(-[a-zA-Z]*[rf][a-zA-Z]*\s+)+(/|~|\$HOME)(\s|$|/\*?\s*$)",
     "recursive delete of root or home"),
    (r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f[a-zA-Z]*\s+/\*",
     "recursive delete of everything under root"),
    (r"\bgit\s+push\b[^|;&]*(--force\b|--force-with-lease\b|\s-f\b)[^|;&]*\b(main|master)\b",
     "force push to main or master"),
    (r"\bgit\s+push\b[^|;&]*\b(main|master)\b[^|;&]*(--force\b|\s-f\b)",
     "force push to main or master"),
    (r"\b(drop\s+(table|database|schema)|truncate\s+table)\b",
     "destructive database statement"),
    (r"\b(mkfs|wipefs)\b|\bdd\b[^|;&]*\bof=/dev/",
     "raw disk write"),
    (r"\b(cat|less|more|head|tail|grep|sed|awk|cp|mv|base64|xxd|strings)\b[^|;&]*"
     r"(?<![\w.-])\.env(?![\w.-]*\.(example|sample|template))(\s|$|['\"])",
     "reading a .env secrets file into output"),
    (r"\b(printenv|env)\b\s*(\||>|$)",
     "dumping the whole environment, secrets included"),
    (r"\becho\b[^|;&]*\$\{?[A-Z0-9_]*(SECRET|TOKEN|PASSWORD|API_KEY|PRIVATE_KEY)",
     "printing a secret variable"),
]


def block_reason(command, gate_file=".release-gate"):
    """Return a reason string if the command must block, else None."""
    text = " ".join(str(command).split())
    lowered = text.lower()
    for pattern, reason in RULES:
        if re.search(pattern, text, re.IGNORECASE):
            return reason
    if re.search(r"\b(deploy|release|publish|promote)\b", lowered) and \
            re.search(r"\b(prod|production|live)\b", lowered):
        if not Path(gate_file).is_file():
            return ("production deploy without a cleared gate file (%s)"
                    % gate_file)
    return None


def command_from_stdin(raw):
    raw = raw.strip()
    if not raw:
        return ""
    try:
        data = json.loads(raw)
    except ValueError:
        return raw
    if isinstance(data, dict):
        tool_input = data.get("tool_input") or {}
        if isinstance(tool_input, dict) and tool_input.get("command"):
            return str(tool_input["command"])
        if data.get("command"):
            return str(data["command"])
    return ""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", nargs="*",
                        help="command to check; omit to read hook JSON on stdin")
    parser.add_argument("--gate-file",
                        default=os.environ.get("RELEASE_GATE_FILE", ".release-gate"),
                        help="gate file that must exist for a production deploy")
    args = parser.parse_args(argv)
    command = " ".join(args.command) if args.command else command_from_stdin(sys.stdin.read())
    if not command:
        print("allow: no command given")
        return 0
    reason = block_reason(command, args.gate_file)
    if reason:
        print("BLOCKED: %s" % reason, file=sys.stderr)
        print("Command: %s" % command, file=sys.stderr)
        return 2
    print("allow: %s" % command)
    return 0


if __name__ == "__main__":
    sys.exit(main())
