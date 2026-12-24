#!/usr/bin/env python3
"""Print a token for the current PR snapshot."""

import argparse
import hashlib
import json
import subprocess
import time


def snapshot(url):
    fields = (
        "state,isDraft,headRefOid,baseRefName,baseRefOid,mergeable,mergeStateStatus,"
        "reviewDecision,statusCheckRollup,latestReviews,updatedAt"
    )
    data = subprocess.check_output(
        ["gh", "pr", "view", "--json", fields, "--", url], timeout=30
    )
    pr = json.loads(data)
    token = hashlib.sha256(json.dumps(pr, sort_keys=True).encode()).hexdigest()
    return token, pr["state"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="GitHub pull request URL")
    parser.add_argument("--since", metavar="TOKEN", help="wait up to 5 min for a change")
    args = parser.parse_args()

    deadline = time.monotonic() + 300
    while True:
        token, state = snapshot(args.url)
        remaining = deadline - time.monotonic()
        if token != args.since or state != "OPEN" or remaining <= 0:
            print(token)
            return
        time.sleep(min(30, remaining))


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.SubprocessError, ValueError, KeyError) as error:
        raise SystemExit(f"pr-wait.py: {error}") from None
