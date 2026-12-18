#!/usr/bin/env python3
"""Prove a fresh install from an extracted release collection.

Follows the copy-by-hand route in docs/INSTALL.md literally, as a
script: make a new project folder, copy every skill folder from
each pack's skills/ folder into the project's .agents/skills/
directory, then run the collection's own doctor and validator on
that copied install with --copied. On top of that it asserts the
things a fresh user needs to be true:

- the expected number of skill folders landed, each with SKILL.md
- exactly the manual skills carry disable-model-invocation
- the install guide and start-here give a first step a non-coder
  can follow, and carry country and currency context forward
- no maintainer, company or assistant name outside the allowed
  owner spots, in the installed skills or the collection surface
  a user installs from (evidence/ and examples/ are maintainer
  files the guide tells users to ignore, so they are out of scope)
- no absolute path from a build machine in that same scope

This is scripted proof. It is not a person. A real fresh user on
their own machine can still hit a dead end this script cannot see,
so a pass here narrows that risk, it does not close it.

Standard library only. No network. Nothing runs on import.
Exit codes: 0 pass, 1 fail, 2 bad usage.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MANUAL_SKILLS = ("start-here", "ship-check", "handover", "retro")
TEXT_SUFFIXES = {".md", ".txt", ".json", ".py", ".yml", ".yaml",
                 ".toml", ".js", ".mjs", ".cjs", ".html", ".css"}
SKIP_DIRS = {".git", "evidence", "examples", "__pycache__"}

# Names that must not appear outside the allowed owner spots. They
# are assembled from fragments so this file passes its own scan:
# writing them out here would put them in the shipping surface.
_OWNER_FIRST = "Pet" + "er"
_OWNER_LAST = "Arch" + "ibong"
_OWNER_HANDLE = _OWNER_LAST + "HQ"
_FORBIDDEN = (_OWNER_FIRST, _OWNER_LAST, _OWNER_HANDLE,
              "Jar" + "vis", "Def" + "ter")
# Assembled from fragments for the same reason as the names above:
# the patterns themselves must not trip the scan.
_ABS_PATH = re.compile(
    r"(?<![\w.-])/(?:" + "ho" + r"me|Use" + r"rs|ro" + r"ot)/[^\s\"')\]]+"
    r"|[A-Za-z]:\\" + "Use" + r"rs\\[^\s\"')\]]+"
    r"|~/" + "work" + r"space/[^\s\"')\]]+")


def owner_spot(rel_path, line, term=None):
    """True when a name on this line sits in an allowed owner spot.

    The repository slug in the README and the install guide is an
    owner spot for the handle only: install commands and release
    links cannot work without it. Any other forbidden name on the
    same line still fails.
    """
    rel = rel_path.replace("\\", "/")
    full = _OWNER_FIRST + " " + _OWNER_LAST
    owner_terms = (_OWNER_FIRST, _OWNER_LAST, _OWNER_HANDLE)
    if term is not None and term not in owner_terms:
        return False
    if rel == "LICENSE" and "Copyright" in line and full in line:
        return True
    if rel == "README.md" and line.startswith("Maintainer:"):
        return True
    if rel == "AGENTS.md" and line.startswith("Owner:"):
        return True
    if rel.endswith("plugin.json") or rel.endswith("marketplace.json"):
        return full in line
    if rel in ("README.md", "docs/INSTALL.md"):
        return (term == _OWNER_HANDLE
                and (_OWNER_HANDLE + "/product-management-pilot") in line)
    return False


def scan_tree(root, label, fails):
    """Name and absolute-path scan over one tree. Returns file count."""
    root = Path(root)
    scanned = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(root)
        if SKIP_DIRS & set(rel.parts):
            continue
        scanned += 1
        text = path.read_text(encoding="utf-8", errors="replace")
        for number, line in enumerate(text.splitlines(), 1):
            for term in _FORBIDDEN:
                if re.search(r"\b%s\b" % re.escape(term), line, re.I):
                    if label == "collection" and owner_spot(str(rel), line, term):
                        continue
                    fails.append(
                        "forbidden name in %s %s:%d, outside the "
                        "allowed owner spots" % (label, rel, number))
            if _ABS_PATH.search(line):
                fails.append(
                    "absolute path from a build machine in %s %s:%d"
                    % (label, rel, number))
    return scanned


def find_skill_folders(collection):
    """Every skill folder, as (pack name, folder), guide shape."""
    found = []
    for pack in sorted(p for p in collection.iterdir() if p.is_dir()):
        skills = pack / "skills"
        if skills.is_dir():
            for folder in sorted(s for s in skills.iterdir() if s.is_dir()):
                found.append((pack.name, folder))
    return found


def run_tool(collection, tool, *args):
    script = collection / "tools" / tool
    if not script.is_file():
        script = Path(__file__).resolve().parent / tool
    result = subprocess.run(
        [sys.executable, str(script)] + list(args),
        capture_output=True, text=True, timeout=300)
    return result.returncode, (result.stdout + result.stderr).strip()


def check(collection, work, expect_skills):
    """Return (fails, oks). Installs into work/project as the guide says."""
    fails, oks = [], []
    collection = Path(collection)
    if not collection.is_dir():
        return ["collection folder does not exist: %s" % collection], oks

    # Persona walk, scripted: a generic owner with an idea and no
    # code makes a project folder and copies the skill folders in.
    # Any role, industry, country, currency, agent, OS and stack:
    # the steps below assume none of them.
    project = Path(work) / "project"
    installed = project / ".agents" / "skills"
    installed.mkdir(parents=True)
    (project / "idea.md").write_text(
        "Idea: customers miss appointments. Is a reminder tool "
        "worth building for a small practice?\n", encoding="utf-8")
    folders = find_skill_folders(collection)
    for _pack, folder in folders:
        shutil.copytree(folder, installed / folder.name)
    landed = sorted(p for p in installed.iterdir() if p.is_dir())
    if len(landed) != expect_skills:
        fails.append("expected %d skill folders installed, found %d"
                     % (expect_skills, len(landed)))
    else:
        oks.append("%d skill folders installed" % len(landed))
    for folder in landed:
        if not (folder / "SKILL.md").is_file():
            fails.append("installed skill %s has no SKILL.md" % folder.name)

    manual = []
    for folder in landed:
        skill_file = folder / "SKILL.md"
        if skill_file.is_file() and "disable-model-invocation: true" in \
                skill_file.read_text(encoding="utf-8", errors="replace"):
            manual.append(folder.name)
    if sorted(manual) != sorted(MANUAL_SKILLS):
        fails.append("manual skills are %s, expected exactly %s"
                     % (", ".join(sorted(manual)) or "none",
                        ", ".join(MANUAL_SKILLS)))
    else:
        oks.append("manual skills: %s" % ", ".join(MANUAL_SKILLS))

    # First step a non-coder can follow, in the guide and the skill.
    guide = collection / "docs" / "INSTALL.md"
    guide_text = guide.read_text(encoding="utf-8", errors="replace") \
        if guide.is_file() else ""
    for phrase in ("Copy the skill folders you want",
                   "Use start-here. I have an idea:"):
        if phrase not in guide_text:
            fails.append("install guide is missing the first-step "
                         "text: %r" % phrase)
    start = installed / "start-here" / "SKILL.md"
    start_text = start.read_text(encoding="utf-8", errors="replace") \
        if start.is_file() else ""
    for phrase in ("Ask for nothing before looking",
                   "Classify what the owner brought",
                   "a country, currency",
                   "End with one next step"):
        if phrase not in start_text:
            fails.append("start-here is missing the first-step "
                         "text: %r" % phrase)
    if not (installed / "propose" / "SKILL.md").is_file():
        fails.append("start-here routes a thin idea to propose, "
                     "but propose is not installed")
    if guide_text and start_text:
        oks.append("guide and start-here first steps present, "
                   "propose route installed")

    # The guide's own checks, on the folders actually installed.
    agents_dir = project / ".agents"
    for tool in ("doctor.py", "validate.py"):
        code, output = run_tool(collection, tool, str(agents_dir), "--copied")
        verdict = [ln for ln in output.splitlines()
                   if ln.startswith(("SUMMARY", "PASS", "FAIL"))]
        if code != 0:
            fails.append("%s on the copied install exited %d: %s"
                         % (tool, code, " | ".join(verdict) or output[-400:]))
        else:
            # Doctor may end WARN when only a reviewer tool is
            # missing; the guide calls that harmless, and the exact
            # verdict is printed, never rounded up to PASS.
            oks.append("%s on the copied install: %s"
                       % (tool, verdict[-1] if verdict else "exit 0"))

    before = len(fails)
    scanned = scan_tree(installed, "installed", fails)
    scanned += scan_tree(collection, "collection", fails)
    if len(fails) == before:
        oks.append("name and absolute-path scan clean over %d text "
                   "files (installed skills plus collection, "
                   "evidence and examples excluded as maintainer "
                   "files)" % scanned)
    return fails, oks


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Prove a fresh copied-folder install from an "
                    "extracted release collection.")
    parser.add_argument("collection",
                        help="extracted full-collection folder")
    parser.add_argument("--work",
                        help="clean folder to install into; a temp "
                             "folder is used when omitted")
    parser.add_argument("--expect-skills", type=int, default=44,
                        help="skill folders expected (default 44)")
    args = parser.parse_args(argv)
    if args.work:
        Path(args.work).mkdir(parents=True, exist_ok=True)
        fails, oks = check(args.collection, args.work, args.expect_skills)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            fails, oks = check(args.collection, tmp, args.expect_skills)
    for line in oks:
        print("OK " + line)
    for line in fails:
        print("FAIL " + line)
    print("SUMMARY %s (%d fail, %d ok)"
          % ("FAIL" if fails else "PASS", len(fails), len(oks)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
