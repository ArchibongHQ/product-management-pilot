#!/usr/bin/env python3
"""Validate a skill collection tree.

A pack is a folder with a skills folder, or with a plugin manifest.
The manifest may sit at .claude-plugin/plugin.json or plugin.json.
Skills live at skills/<name>/SKILL.md with simple frontmatter.
A skill copied alone must keep working, so every relative file
reference in a SKILL.md (a backtick path or link target starting
with references/, ./ or ../) must resolve inside its own skill
folder. Example paths in a user app are not skill references.
House style is never imposed: dash and forbidden term scans run
only when the user turns them on with flags or a config file in
their own repo (--config, keys: forbid, ban_dashes).

Exit codes: 0 clean, 1 errors found, 2 bad usage.
No network. Nothing runs on import.
"""
import argparse
import json
import re
import sys
from pathlib import Path

BANNED_DASHES = ("\u2014", "\u2013")
PROSE_SUFFIXES = {".md", ".txt", ".json"}
WORDS_PER_TOKEN = 1.33


def parse_frontmatter(text):
    """Return (fields, error). Fields is a dict of plain string values."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, "missing frontmatter opening ---"
    fields = {}
    key = None
    for line in lines[1:]:
        if line.strip() == "---":
            return fields, None
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            key = match.group(1)
            value = match.group(2).strip().strip('"').strip("'")
            fields[key] = "" if value in (">", "|", ">-", "|-") else value
        elif key and line.startswith((" ", "\t")):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields, "missing frontmatter closing ---"


def find_packs(root):
    root = Path(root)
    if (root / "skills").is_dir() or manifest_path(root):
        return [root]
    packs = []
    for child in sorted(p for p in root.iterdir() if p.is_dir()):
        if (child / "skills").is_dir() or manifest_path(child):
            packs.append(child)
        else:
            for grand in sorted(p for p in child.iterdir() if p.is_dir()):
                if (grand / "skills").is_dir() or manifest_path(grand):
                    packs.append(grand)
    return packs


def manifest_path(pack):
    for cand in (pack / ".claude-plugin" / "plugin.json", pack / "plugin.json"):
        if cand.is_file():
            return cand
    return None


def is_manual(fields):
    return fields.get("disable-model-invocation", "").lower() == "true"


def estimate_tokens(text):
    return round(len(text.split()) * WORDS_PER_TOKEN)


REFERENCE_RE = re.compile(r"`([^`\n]+)`|\]\(([^)\n]+)\)")


def reference_errors(skill_file, text):
    """Relative references must resolve inside the skill folder.

    A skill copied alone keeps only its own folder, so a reference
    that climbs out of it, or points at a missing file inside it,
    breaks on a copied-folder install.
    """
    errors = []
    skill_dir = skill_file.parent.resolve()
    for number, line in enumerate(text.splitlines(), 1):
        for match in REFERENCE_RE.finditer(line):
            ref = (match.group(1) or match.group(2)).strip()
            ref = ref.split("#", 1)[0].split(" ", 1)[0]
            if not ref.startswith(("references/", "./", "../")):
                continue
            if any(char in ref for char in "<>*{}$"):
                continue
            target = (skill_dir / ref).resolve()
            if not target.is_relative_to(skill_dir):
                errors.append(
                    "%s:%d: reference %r resolves outside the skill "
                    "folder, so a copied-alone skill breaks"
                    % (skill_file, number, ref))
            elif not target.exists():
                errors.append(
                    "%s:%d: reference %r does not resolve inside the "
                    "skill folder" % (skill_file, number, ref))
    return errors


def validate(root, forbid=(), ban_dashes=False, copied=False):
    """Return (errors, notes). Errors and notes are file:line strings."""
    root = Path(root)
    errors, notes = [], []
    if not root.is_dir():
        return ["%s:1: root folder does not exist" % root], notes
    packs = find_packs(root)
    if not packs:
        return ["%s:1: no packs found (no skills folder or plugin.json)" % root], notes
    seen_names = {}
    total_tokens = 0
    for pack in packs:
        manifest = manifest_path(pack)
        if manifest is None and not copied:
            errors.append("%s:1: pack has no plugin.json" % pack)
        elif manifest is not None:
            try:
                data = json.loads(manifest.read_text(encoding="utf-8"))
            except (ValueError, UnicodeDecodeError) as exc:
                errors.append("%s:1: plugin.json is not valid JSON (%s)" % (manifest, exc))
                data = {}
            for field in ("name", "version", "description"):
                if not str(data.get(field, "")).strip():
                    errors.append("%s:1: plugin.json missing %s" % (manifest, field))
            if data.get("name") and data["name"] != pack.name:
                errors.append(
                    "%s:1: plugin name %r does not match folder %r"
                    % (manifest, data["name"], pack.name))
        codex_manifest = pack / ".codex-plugin" / "plugin.json"
        if codex_manifest.is_file():
            try:
                cdata = json.loads(codex_manifest.read_text(encoding="utf-8"))
            except (ValueError, UnicodeDecodeError) as exc:
                errors.append("%s:1: codex plugin.json is not valid JSON (%s)"
                              % (codex_manifest, exc))
                cdata = {}
            if cdata.get("name") and cdata["name"] != pack.name:
                errors.append(
                    "%s:1: codex plugin name %r does not match folder %r"
                    % (codex_manifest, cdata["name"], pack.name))
            for field in ("version", "description"):
                if not str(cdata.get(field, "")).strip():
                    errors.append("%s:1: codex plugin.json missing %s"
                                  % (codex_manifest, field))
            if not str(cdata.get("author", {}).get("name", "")).strip():
                errors.append("%s:1: codex plugin.json missing author.name"
                              % codex_manifest)
            if not str(cdata.get("interface", {}).get(
                    "displayName", "")).strip():
                errors.append(
                    "%s:1: codex plugin.json missing interface.displayName"
                    % codex_manifest)
            skills_path = str(cdata.get("skills", ""))
            if skills_path and not (pack / skills_path).is_dir():
                errors.append("%s:1: codex skills path %r does not resolve"
                              % (codex_manifest, skills_path))
        if not copied and not (pack / "README.md").is_file():
            errors.append("%s:1: pack has no README.md" % pack)
        skills_dir = pack / "skills"
        skill_files = sorted(skills_dir.glob("*/SKILL.md")) if skills_dir.is_dir() else []
        if not skill_files:
            errors.append("%s:1: pack has no skills" % pack)
        for skill_file in skill_files:
            text = skill_file.read_text(encoding="utf-8", errors="replace")
            errors.extend(reference_errors(skill_file, text))
            fields, err = parse_frontmatter(text)
            if err:
                errors.append("%s:1: %s" % (skill_file, err))
                continue
            name = fields.get("name", "")
            if name != skill_file.parent.name:
                errors.append(
                    "%s:2: skill name %r does not match folder %r"
                    % (skill_file, name, skill_file.parent.name))
            if name in seen_names:
                errors.append(
                    "%s:2: duplicate skill name %r, first seen in %s"
                    % (skill_file, name, seen_names[name]))
            else:
                seen_names[name] = str(skill_file)
            description = fields.get("description", "")
            words = len(description.split())
            if not 10 <= words <= 45:
                errors.append(
                    "%s:3: description is %d words, must be 10 to 45"
                    % (skill_file, words))
            tokens = estimate_tokens(description)
            if is_manual(fields):
                notes.append("MANUAL %s (%d description tokens, not always carried)"
                             % (name, tokens))
            else:
                total_tokens += tokens
                notes.append("AUTO %s (%d description tokens)" % (name, tokens))
        for path in sorted(pack.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in PROSE_SUFFIXES:
                continue
            if ".git" in path.parts:
                continue
            for number, line in enumerate(
                    path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if ban_dashes and any(dash in line for dash in BANNED_DASHES):
                    errors.append("%s:%d: banned dash character in prose" % (path, number))
                lowered = line.lower()
                for term in forbid:
                    if term and term.lower() in lowered:
                        errors.append(
                            "%s:%d: forbidden term %r" % (path, number, term))
    notes.append("TOTAL always-carried description tokens: %d "
                 "(estimate, words x 1.33, manual skills excluded)" % total_tokens)
    return errors, notes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", help="collection root, or one pack folder")
    parser.add_argument("--forbid", action="append", default=[],
                        help="forbidden term to scan for; repeat as needed")
    parser.add_argument("--forbid-file",
                        help="file with one forbidden term per line")
    parser.add_argument("--ban-dashes", action="store_true",
                        help="also flag em and en dash characters in prose")
    parser.add_argument("--config",
                        help="JSON config in the user repo: forbid, ban_dashes")
    parser.add_argument("--copied", action="store_true",
                        help="copied-folder install: skill folders only, "
                             "no pack manifest or pack README required")
    args = parser.parse_args(argv)
    forbid = list(args.forbid)
    if args.forbid_file:
        forbid += [line.strip() for line in
                   Path(args.forbid_file).read_text(encoding="utf-8").splitlines()
                   if line.strip() and not line.startswith("#")]
    ban_dashes = args.ban_dashes
    if args.config:
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
        forbid += list(config.get("forbid", []))
        ban_dashes = ban_dashes or bool(config.get("ban_dashes"))
    errors, notes = validate(args.root, forbid, ban_dashes, copied=args.copied)
    for note in notes:
        print(note)
    for error in errors:
        print("ERROR " + error)
    print("FAIL %d error(s)" % len(errors) if errors else "PASS no errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
