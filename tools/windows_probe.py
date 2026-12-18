#!/usr/bin/env python3
"""Report Windows shell traps in a command string. Pure analysis.

Runs on any operating system. It never runs the command. It flags
unquoted paths with spaces, mixed variable styles, backslash paths
passed to tools that expect forward slashes, unbalanced quotes,
shell metacharacters, and, with --file, CRLF endings and byte order
marks that break scripts and JSON parsers.

Exit codes: 0 no traps, 1 traps found, 2 bad usage.
"""
import argparse
import re
import sys
from pathlib import Path


def probe(command, platform="windows"):
    traps = []
    if command.count('"') % 2:
        traps.append("unbalanced double quotes")
    if re.search(r"[A-Za-z]:\\[^\"']*\s", command):
        traps.append("unquoted Windows path containing a space; quote the path")
    if re.search(r"\s/[A-Za-z][^\"']*\s[^\"']*/", command) and platform == "windows":
        traps.append("POSIX style path may be rewritten by Git Bash; "
                     "check argument conversion")
    if "%" in command and "$" in command:
        traps.append("mixed %VAR% and $VAR styles; cmd and PowerShell "
                     "expand different forms")
    if platform == "windows" and re.search(r"\$[A-Za-z_{]", command):
        traps.append("$VAR does not expand in cmd.exe; use %VAR% there "
                     "or $env:VAR in PowerShell")
    if platform == "posix" and re.search(r"%[A-Za-z_]+%", command):
        traps.append("%VAR% does not expand in POSIX shells; use $VAR")
    if "\\" in command and re.search(r"\b(python|node|git|curl)\b", command):
        traps.append("backslash path passed to a cross-platform tool; "
                     "forward slashes are safer")
    if re.search(r"(^|\s)(rm|ls|cat|grep|sed|awk|chmod|touch)\s", command) \
            and platform == "windows":
        traps.append("POSIX command name; cmd.exe and PowerShell may not "
                     "have it, or may alias it differently")
    if "&&" in command and platform == "windows":
        traps.append("&& works in newer PowerShell and cmd, but not in "
                     "Windows PowerShell 5.1")
    if re.search(r"[^\\]\*(?=\s|$)", command) and platform == "windows":
        traps.append("wildcards are not expanded by cmd.exe; the program "
                     "must expand them itself")
    if re.search(r"[^\x00-\x7f]", command):
        traps.append("non-ASCII text in the command; console code pages "
                     "can mangle it, prefer UTF-8 files")
    if len(command) > 8000 and platform == "windows":
        traps.append("command is over about 8000 characters; cmd.exe "
                     "will refuse it, use a file or stdin")
    return traps


def probe_file(path):
    data = Path(path).read_bytes()
    traps = []
    if data.startswith(b"\xef\xbb\xbf"):
        traps.append("%s starts with a UTF-8 byte order mark; some JSON "
                     "and script parsers reject it" % path)
    if b"\r\n" in data:
        traps.append("%s has CRLF line endings; shell scripts with CRLF "
                     "fail on Linux and in containers" % path)
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        traps.append("%s is not valid UTF-8" % path)
    return traps


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", nargs="*", help="command string to analyse")
    parser.add_argument("--platform", choices=("windows", "posix"),
                        default="windows")
    parser.add_argument("--file", action="append", default=[],
                        help="also check a file for CRLF, BOM and encoding")
    args = parser.parse_args(argv)
    traps = probe(" ".join(args.command), args.platform) if args.command else []
    for path in args.file:
        traps += probe_file(path)
    for trap in traps:
        print("TRAP " + trap)
    print("FAIL %d trap(s) found" % len(traps) if traps else "PASS no traps found")
    return 1 if traps else 0


if __name__ == "__main__":
    sys.exit(main())
