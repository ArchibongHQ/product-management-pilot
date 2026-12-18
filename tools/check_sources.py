#!/usr/bin/env python3
"""Check a cited sources list is well formed and not stale.

The file is JSON: a list, or an object with a sources list. Each
entry needs a url and a checked date (YYYY-MM-DD). A title is
optional. Offline by default. The network is touched only when the
user passes --online, and then only the listed urls.

Exit codes: 0 clean, 1 problems found, 2 bad usage.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path
from urllib.parse import urlparse


def load_sources(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("sources", [])
    return data


def check(sources, max_age_days=180, today=None):
    today = today or datetime.date.today()
    errors = []
    if not isinstance(sources, list) or not sources:
        return ["sources list is empty or not a list"]
    seen = set()
    for index, entry in enumerate(sources):
        label = "sources[%d]" % index
        if not isinstance(entry, dict):
            errors.append("%s must be an object" % label)
            continue
        url = str(entry.get("url", ""))
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            errors.append("%s url is not a valid web address: %r" % (label, url))
        if url in seen:
            errors.append("%s url is duplicated: %s" % (label, url))
        seen.add(url)
        raw_date = str(entry.get("checked", ""))
        try:
            checked = datetime.date.fromisoformat(raw_date)
        except ValueError:
            errors.append("%s checked date must be YYYY-MM-DD, got %r"
                          % (label, raw_date))
            continue
        age = (today - checked).days
        if age < 0:
            errors.append("%s checked date is in the future: %s" % (label, raw_date))
        elif age > max_age_days:
            errors.append("%s is stale: checked %s, %d days ago, limit %d"
                          % (label, raw_date, age, max_age_days))
    return errors


def check_online(sources, timeout=10):
    import urllib.error
    import urllib.request
    errors = []
    for entry in sources:
        url = str(entry.get("url", ""))
        request = urllib.request.Request(url, method="HEAD",
                                         headers={"User-Agent": "source-check"})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                if response.status >= 400:
                    errors.append("%s returned status %d" % (url, response.status))
        except (urllib.error.URLError, OSError) as exc:
            errors.append("%s did not resolve: %s" % (url, exc))
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="sources JSON file")
    parser.add_argument("--max-age-days", type=int, default=180,
                        help="stale limit in days (default 180)")
    parser.add_argument("--today", help="override today, YYYY-MM-DD, for tests")
    parser.add_argument("--online", action="store_true",
                        help="also check each url resolves (network)")
    args = parser.parse_args(argv)
    try:
        sources = load_sources(args.file)
    except (OSError, ValueError) as exc:
        print("ERROR cannot read sources: %s" % exc)
        return 1
    today = datetime.date.fromisoformat(args.today) if args.today else None
    errors = check(sources, args.max_age_days, today)
    if args.online and not errors:
        errors += check_online(sources)
    for error in errors:
        print("ERROR " + error)
    if errors:
        print("FAIL %d problem(s)" % len(errors))
        return 1
    print("PASS %d source(s), none older than %d days%s"
          % (len(sources), args.max_age_days,
             ", all resolved online" if args.online else ", offline check"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
