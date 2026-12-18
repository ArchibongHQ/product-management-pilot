#!/usr/bin/env python3
"""WCAG contrast ratio for two hex colours.

Reports the ratio and pass or fail for AA and AAA, normal and large
text. Large text means at least 18pt, or 14pt bold.

Exit codes: 0 ok (or required level passed), 1 required level
failed, 2 bad usage.
"""
import argparse
import sys


def parse_hex(value):
    text = value.strip().lstrip("#")
    if len(text) == 3:
        text = "".join(ch * 2 for ch in text)
    if len(text) != 6:
        raise ValueError("expected a hex colour like #1a2b3c or #abc")
    return tuple(int(text[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def luminance(rgb):
    def channel(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(foreground, background):
    lum_a = luminance(parse_hex(foreground))
    lum_b = luminance(parse_hex(background))
    lighter, darker = max(lum_a, lum_b), min(lum_a, lum_b)
    return (lighter + 0.05) / (darker + 0.05)


LEVELS = {
    "aa-normal": 4.5,
    "aa-large": 3.0,
    "aaa-normal": 7.0,
    "aaa-large": 4.5,
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("foreground", help="text colour, hex")
    parser.add_argument("background", help="background colour, hex")
    parser.add_argument("--require", choices=sorted(LEVELS),
                        help="exit 1 unless this level passes")
    args = parser.parse_args(argv)
    try:
        value = ratio(args.foreground, args.background)
    except ValueError as exc:
        parser.error(str(exc))
    print("Contrast %s on %s: %.2f to 1"
          % (args.foreground, args.background, value))
    for level, needed in LEVELS.items():
        print("%s (needs %.1f): %s"
              % (level.upper(), needed, "PASS" if value >= needed else "FAIL"))
    if args.require and value < LEVELS[args.require]:
        print("Required level %s not met" % args.require)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
