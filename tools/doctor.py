#!/usr/bin/env python3
"""Check an installed collection end to end.

Checks packs, manifests, skill frontmatter, and that every Python
script compiles. Reviewer command line tools on PATH are reported.
A missing reviewer is a warning, never a failure on its own.
Reviewer tools are detected, or configured by the user with
--reviewer or a config file in their repo (key: reviewers).
Works on any operating system and any agent setup; it reports the
platform and Python version so a fresh user can prove an install.

Exit codes: 0 pass or warn only, 1 fail, 2 bad usage.
"""
import argparse
import json
import platform
import py_compile
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import find_packs, manifest_path, parse_frontmatter

REVIEWERS = ("codex", "claude", "grok", "gemini")


def check(root, reviewers=REVIEWERS, copied=False):
    """Return (fails, warns, oks) as lists of plain strings."""
    root = Path(root)
    fails, warns, oks = [], [], []
    if not root.is_dir():
        return ["root folder does not exist: %s" % root], warns, oks
    packs = find_packs(root)
    if not packs:
        fails.append("no packs found under %s" % root)
    for pack in packs:
        if manifest_path(pack) is None and not copied:
            fails.append("pack %s has no plugin.json" % pack.name)
        elif manifest_path(pack) is None:
            oks.append("copied-folder install, no pack manifest expected")
        else:
            oks.append("pack %s manifest present" % pack.name)
        skills_dir = pack / "skills"
        files = sorted(skills_dir.glob("*/SKILL.md")) if skills_dir.is_dir() else []
        if not files:
            fails.append("pack %s has no skills" % pack.name)
        for skill_file in files:
            fields, err = parse_frontmatter(
                skill_file.read_text(encoding="utf-8", errors="replace"))
            if err or not fields.get("name") or not fields.get("description"):
                fails.append("skill does not parse: %s" % skill_file)
        if files:
            oks.append("pack %s has %d skill(s)" % (pack.name, len(files)))
    scripts = [p for p in sorted(root.rglob("*.py")) if ".git" not in p.parts]
    with tempfile.TemporaryDirectory() as tmp:
        for script in scripts:
            try:
                py_compile.compile(str(script),
                                   cfile=str(Path(tmp) / (script.name + "c")),
                                   doraise=True)
            except py_compile.PyCompileError as exc:
                fails.append("script does not compile: %s (%s)" % (script, exc.msg))
    if scripts:
        oks.append("%d Python script(s) checked" % len(scripts))
    elif copied:
        oks.append("no Python scripts in this copied install, none needed")
    else:
        warns.append("no Python scripts found under %s" % root)
    oks.append("platform %s, Python %s"
               % (platform.system() or "unknown", platform.python_version()))
    found = [name for name in reviewers if shutil.which(name)]
    missing = [name for name in reviewers if name not in found]
    if found:
        oks.append("reviewer tools on PATH: %s" % ", ".join(found))
    if missing:
        warns.append("reviewer tools not on PATH: %s" % ", ".join(missing))
    if not found:
        warns.append("no reviewer tool available; fresh review cannot run")
    return fails, warns, oks


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", help="install root, or one pack folder")
    parser.add_argument("--reviewer", action="append", default=[],
                        help="reviewer tool to look for; repeat as needed")
    parser.add_argument("--config",
                        help="JSON config in the user repo: reviewers")
    parser.add_argument("--copied", action="store_true",
                        help="copied-folder install: skill folders only, "
                             "no pack manifest required")
    args = parser.parse_args(argv)
    reviewers = list(args.reviewer)
    if args.config:
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
        reviewers += list(config.get("reviewers", []))
    fails, warns, oks = check(args.root, reviewers or REVIEWERS, copied=args.copied)
    for line in oks:
        print("OK " + line)
    for line in warns:
        print("WARN " + line)
    for line in fails:
        print("FAIL " + line)
    verdict = "FAIL" if fails else ("WARN" if warns else "PASS")
    print("SUMMARY %s (%d fail, %d warn, %d ok)"
          % (verdict, len(fails), len(warns), len(oks)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
