#!/usr/bin/env python3
"""Syntax-check every .mjs and .cjs file under a root with node --check.

This replaces a shell for-loop so the check runs the same on Windows,
macOS and Linux. Standard library only. Files under node_modules and
.git are skipped, since they are not part of the collection.

Usage: python3 tools/node_syntax_check.py [root]   (root defaults to .)
Exit codes: 0 all files parse, 1 a file failed or node is missing,
2 bad usage.
"""
import shutil
import subprocess
import sys
from pathlib import Path

SKIP_DIRS = {"node_modules", ".git"}


def collect(root):
    files = []
    for path in sorted(root.rglob("*")):
        if path.suffix not in (".mjs", ".cjs") or not path.is_file():
            continue
        if SKIP_DIRS.intersection(path.relative_to(root).parts):
            continue
        files.append(path)
    return files


def main(argv):
    if len(argv) > 2:
        print("usage: node_syntax_check.py [root]", file=sys.stderr)
        return 2
    root = Path(argv[1]) if len(argv) == 2 else Path(".")
    if not root.is_dir():
        print("not a directory: %s" % root, file=sys.stderr)
        return 2
    node = shutil.which("node")
    if node is None:
        print("node not found on PATH; cannot syntax-check", file=sys.stderr)
        return 1
    files = collect(root)
    failures = 0
    for path in files:
        result = subprocess.run([node, "--check", str(path)],
                                capture_output=True, text=True, timeout=60)
        if result.returncode != 0:
            failures += 1
            print("FAIL %s" % path)
            detail = (result.stderr or result.stdout).strip()
            if detail:
                print(detail)
    print("node --check: %d file(s), %d failure(s)" % (len(files), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
