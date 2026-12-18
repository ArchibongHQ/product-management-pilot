#!/usr/bin/env python3
"""Hook guard: block work under the wrong git identity.

Expected name and email come from flags or the EXPECTED_GIT_NAME and
EXPECTED_GIT_EMAIL environment variables. Actual values come from
git config in the repo folder.

Exit codes: 0 identity matches, 2 mismatch or unset, 3 no expected
identity configured (nothing to check against, so say so loudly).
"""
import argparse
import os
import subprocess
import sys


def git_config(repo, key):
    try:
        result = subprocess.run(
            ["git", "-C", repo, "config", key],
            capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def check(repo, expected_name, expected_email):
    """Return (exit_code, message)."""
    if not expected_name and not expected_email:
        return 3, ("no expected identity set; pass --name/--email or set "
                   "EXPECTED_GIT_NAME and EXPECTED_GIT_EMAIL")
    actual_name = git_config(repo, "user.name")
    actual_email = git_config(repo, "user.email")
    problems = []
    if expected_name and actual_name != expected_name:
        problems.append("user.name is %r, expected %r" % (actual_name, expected_name))
    if expected_email and actual_email.lower() != expected_email.lower():
        problems.append("user.email is %r, expected %r" % (actual_email, expected_email))
    if problems:
        return 2, "BLOCKED wrong git identity: " + "; ".join(problems)
    return 0, "allow: git identity %s <%s>" % (actual_name, actual_email)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".", help="repo folder (default .)")
    parser.add_argument("--name", default=os.environ.get("EXPECTED_GIT_NAME", ""),
                        help="expected git user.name")
    parser.add_argument("--email", default=os.environ.get("EXPECTED_GIT_EMAIL", ""),
                        help="expected git user.email")
    args = parser.parse_args(argv)
    if not sys.stdin.isatty():
        sys.stdin.read()  # consume hook JSON if piped; it is not needed here
    code, message = check(args.repo, args.name, args.email)
    print(message, file=sys.stderr if code else sys.stdout)
    return code


if __name__ == "__main__":
    sys.exit(main())
