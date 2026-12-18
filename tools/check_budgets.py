#!/usr/bin/env python3
"""Check an instruction file budget and its reachable references.

Counts words and estimated tokens (words x 1.33). Every local
markdown link and every backtick path that looks like a file path
must exist, resolved from the file folder or the --root folder.

Exit codes: 0 within budget and all references exist, 1 otherwise,
2 bad usage.
"""
import argparse
import re
import sys
from pathlib import Path

PATH_SUFFIXES = (".md", ".py", ".json", ".txt", ".toml", ".yaml", ".yml",
                 ".sh", ".html", ".css", ".js", ".ts")


def references(text):
    refs = []
    for target in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", text):
        refs.append(target)
    for target in re.findall(r"`([^`\n]+)`", text):
        target = target.strip()
        if " " in target or target.startswith(("http", "#", "-", "$")):
            continue
        if "/" in target or target.endswith(PATH_SUFFIXES):
            refs.append(target)
    cleaned = []
    for ref in refs:
        ref = ref.split("#")[0].strip("<>")
        if ref and not ref.startswith(("http://", "https://", "mailto:")):
            cleaned.append(ref)
    return sorted(set(cleaned))


def check(path, max_words=None, max_tokens=None, root=None):
    """Return (errors, words, tokens)."""
    path = Path(path)
    if not path.is_file():
        return ["file does not exist: %s" % path], 0, 0
    text = path.read_text(encoding="utf-8", errors="replace")
    words = len(text.split())
    tokens = round(words * 1.33)
    errors = []
    if max_words is not None and words > max_words:
        errors.append("%s: %d words over budget %d" % (path, words, max_words))
    if max_tokens is not None and tokens > max_tokens:
        errors.append("%s: %d tokens over budget %d" % (path, tokens, max_tokens))
    bases = [path.parent] + ([Path(root)] if root else [])
    for ref in references(text):
        if ref.startswith(("/", "~")):
            continue  # absolute paths are machine specific, not checked
        if not any((base / ref).exists() for base in bases):
            errors.append("%s: reference does not exist: %s" % (path, ref))
    return errors, words, tokens


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="instruction file to check")
    parser.add_argument("--max-words", type=int, help="word budget")
    parser.add_argument("--max-tokens", type=int, help="estimated token budget")
    parser.add_argument("--root", help="extra folder to resolve references from")
    args = parser.parse_args(argv)
    errors, words, tokens = check(args.file, args.max_words, args.max_tokens, args.root)
    print("%s: %d words, about %d tokens (words x 1.33)"
          % (args.file, words, tokens))
    for error in errors:
        print("ERROR " + error)
    print("FAIL %d problem(s)" % len(errors) if errors else "PASS")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
