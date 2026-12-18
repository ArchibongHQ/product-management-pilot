#!/usr/bin/env python3
"""Find skills whose descriptions claim the same work.

Overlap is the Jaccard score of content words in two descriptions:
shared words divided by all distinct words. Pairs at or above the
threshold are reported. Two skills with the same name are an error.

Exit codes: 0 no collisions, 1 collisions or duplicate names,
2 bad usage.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import parse_frontmatter

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "before", "by", "for",
    "from", "in", "into", "is", "it", "not", "of", "on", "or", "that",
    "the", "this", "to", "use", "used", "using", "when", "with", "you",
    "your", "only", "never", "each", "every", "any", "all",
}


def content_words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower())
            if w not in STOPWORDS and len(w) > 2}


def collect(roots):
    """Return list of (name, description, path) for every SKILL.md."""
    skills = []
    for root in roots:
        for skill_file in sorted(Path(root).rglob("SKILL.md")):
            if ".git" in skill_file.parts:
                continue
            fields, err = parse_frontmatter(
                skill_file.read_text(encoding="utf-8", errors="replace"))
            if err:
                continue
            skills.append((fields.get("name", skill_file.parent.name),
                           fields.get("description", ""), str(skill_file)))
    return skills


def collisions(skills, threshold):
    pairs = []
    for i, (name_a, desc_a, path_a) in enumerate(skills):
        words_a = content_words(desc_a)
        for name_b, desc_b, path_b in skills[i + 1:]:
            words_b = content_words(desc_b)
            union = words_a | words_b
            score = len(words_a & words_b) / len(union) if union else 0.0
            if score >= threshold:
                pairs.append((round(score, 3), name_a, name_b, path_a, path_b))
    return sorted(pairs, reverse=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("roots", nargs="+", help="two or more skill roots")
    parser.add_argument("--threshold", type=float, default=0.35,
                        help="Jaccard score to report (default 0.35)")
    parser.add_argument("--warn-only", action="store_true",
                        help="report collisions but exit 0")
    args = parser.parse_args(argv)
    if len(args.roots) < 2:
        parser.error("give two or more skill roots")
    skills = collect(args.roots)
    print("Checked %d skill(s), threshold %.2f" % (len(skills), args.threshold))
    names = {}
    duplicates = []
    for name, _desc, path in skills:
        if name in names:
            duplicates.append((name, names[name], path))
        else:
            names[name] = path
    for name, first, second in duplicates:
        print("ERROR duplicate skill name %r: %s and %s" % (name, first, second))
    pairs = collisions(skills, args.threshold)
    for score, name_a, name_b, path_a, path_b in pairs:
        print("COLLISION %.3f %s <> %s" % (score, name_a, name_b))
        print("  %s" % path_a)
        print("  %s" % path_b)
    if duplicates:
        return 1
    if pairs and not args.warn_only:
        return 1
    print("PASS no collisions" if not pairs else "WARN collisions reported")
    return 0


if __name__ == "__main__":
    sys.exit(main())
