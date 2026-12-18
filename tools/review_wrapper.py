#!/usr/bin/env python3
"""Run a fresh reviewer tool with a brief and capture its verdict.

The reviewer is any command line tool the user has. Known families
are detected on PATH, or set --command to any tool. The brief text
goes to the tool on stdin, unless the command contains {brief},
which is replaced with the brief file path. Ask the reviewer to end
with a line like: VERDICT: PASS

Config lives in the user repo: --config may point at a JSON file
with reviewer_command, reviewer_order and timeout_seconds keys.
Nothing phones home. This script only runs the tool the user named.

Exit codes: 0 reviewer ran, 1 verdict fail with --fail-on-verdict,
2 bad usage, 3 no reviewer available, 4 reviewer timed out or failed
to start. It never silently skips the review.
"""
import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_ORDER = ("codex", "claude", "grok", "gemini")
DEFAULT_COMMANDS = {
    "codex": ["codex", "exec", "-"],
    "claude": ["claude", "-p"],
    "grok": ["grok", "-p"],
    "gemini": ["gemini", "-p"],
}


def load_config(path):
    if not path:
        return {}
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SystemExit("ERROR cannot read config %s: %s" % (path, exc))
    return data if isinstance(data, dict) else {}


def pick_reviewer(order, which=shutil.which):
    for name in order:
        if which(name):
            return name
    return None


def split_command(command, windows=None):
    """Split a reviewer command string into argv.

    POSIX shlex eats backslashes, which destroys Windows paths such
    as C:\\tools\\reviewer.exe, so on Windows split without POSIX
    rules and strip the quotes shlex then leaves behind.
    """
    if windows is None:
        windows = os.name == "nt"
    if windows:
        return [token.strip('"')
                for token in shlex.split(command, posix=False)]
    return shlex.split(command)


def build_command(args, config):
    """Return (label, argv) or (None, None) when no reviewer exists."""
    command = args.command or config.get("reviewer_command")
    if command:
        argv = split_command(command) if isinstance(command, str) else list(command)
        return argv[0], argv
    order = [args.reviewer] if args.reviewer else list(
        config.get("reviewer_order") or DEFAULT_ORDER)
    name = pick_reviewer(order)
    if name is None:
        return None, None
    return name, list(DEFAULT_COMMANDS.get(name, [name]))


def parse_verdict(text):
    verdict = None
    for line in text.splitlines():
        stripped = line.strip().upper()
        if stripped.startswith("VERDICT:"):
            verdict = stripped.split(":", 1)[1].strip()
    return verdict


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--brief", required=True, help="brief file for the reviewer")
    parser.add_argument("--out", required=True, help="file to write the verdict to")
    parser.add_argument("--reviewer", help="reviewer tool name to use")
    parser.add_argument("--command",
                        help="full reviewer command; {brief} means brief path")
    parser.add_argument("--config", help="JSON config file in the user repo")
    parser.add_argument("--timeout", type=int, default=None,
                        help="seconds to wait (default 600)")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the plan and run nothing")
    parser.add_argument("--fail-on-verdict", action="store_true",
                        help="exit 1 when the verdict is not PASS")
    args = parser.parse_args(argv)
    config = load_config(args.config)
    timeout = args.timeout or int(config.get("timeout_seconds", 600))
    brief_path = Path(args.brief)
    if not brief_path.is_file():
        print("ERROR brief file does not exist: %s" % brief_path)
        return 2
    label, command = build_command(args, config)
    if args.dry_run:
        print("DRY RUN reviewer: %s" % (label or "none found"))
        print("DRY RUN command: %s" % (" ".join(command) if command else "none"))
        print("DRY RUN brief: %s, out: %s, timeout: %ds"
              % (brief_path, args.out, timeout))
        return 0
    if command is None:
        print("ERROR no reviewer tool found on PATH. Install one, or set "
              "--command or reviewer_command in your config. "
              "The review was NOT skipped quietly; it did not run.",
              file=sys.stderr)
        return 3
    brief_text = brief_path.read_text(encoding="utf-8", errors="replace")
    argv = [part.replace("{brief}", str(brief_path)) for part in command]
    stdin_text = None if any("{brief}" in part for part in command) else brief_text
    try:
        result = subprocess.run(argv, input=stdin_text, capture_output=True,
                                text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        print("ERROR reviewer %s timed out after %ds" % (label, timeout),
              file=sys.stderr)
        return 4
    except OSError as exc:
        print("ERROR reviewer %s failed to start: %s" % (label, exc),
              file=sys.stderr)
        return 4
    output = result.stdout
    if result.stderr.strip():
        output += "\n[stderr]\n" + result.stderr
    verdict = parse_verdict(output)
    Path(args.out).write_text(
        "Reviewer: %s\nCommand: %s\nExit code: %d\nVerdict: %s\n\n%s"
        % (label, " ".join(argv), result.returncode, verdict or "not stated", output),
        encoding="utf-8")
    print("Reviewer %s finished, exit %d, verdict: %s"
          % (label, result.returncode, verdict or "not stated"))
    print("Full output written to %s" % args.out)
    if args.fail_on_verdict and verdict != "PASS":
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
