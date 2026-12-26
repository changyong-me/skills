#!/usr/bin/env python3
"""Watch a PR or stack until every PR is merged or ready to merge."""

import argparse
import json
import os
import subprocess
import sys
import time
from enum import Enum


class Outcome(Enum):
    DONE = "done"
    WAIT = "waiting"
    STOP = "blocked"


def assess(pr, previous):
    if pr["state"] == "MERGED":
        return Outcome.DONE, "merged"
    if pr["state"] == "CLOSED":
        return Outcome.STOP, "closed without merging"
    if pr["state"] != "OPEN":
        raise ValueError(f"unexpected PR state {pr['state']!r}")

    merge = pr["mergeStateStatus"]
    review = pr["reviewDecision"]
    rollup = pr["statusCheckRollup"]
    checks = rollup["state"] if rollup is not None else None

    if pr["mergeable"] == "CONFLICTING" or merge in ("DIRTY", "BEHIND"):
        reason = "behind" if merge == "BEHIND" else "conflict"
        return Outcome.STOP, f"{reason}, rebase needed against {pr['baseRefName']}"
    if pr["isDraft"] or merge == "DRAFT":
        return Outcome.STOP, "draft"
    if checks in ("FAILURE", "ERROR"):
        return Outcome.STOP, f"CI {checks}"
    if review == "CHANGES_REQUESTED":
        return Outcome.STOP, "changes requested"
    if checks in ("EXPECTED", "PENDING"):
        return Outcome.WAIT, f"CI {checks}"
    if review == "REVIEW_REQUIRED":
        return Outcome.WAIT, "required approval pending"
    if merge == "UNKNOWN" or pr["mergeable"] == "UNKNOWN":
        return Outcome.WAIT, "GitHub is determining mergeability"
    if checks is None and (
        previous is None
        or previous["headRefOid"] != pr["headRefOid"]
        or previous["statusCheckRollup"] is not None
    ):
        return Outcome.WAIT, "no CI checks yet, checking again next poll"
    if (merge in ("CLEAN", "HAS_HOOKS") and pr["mergeable"] == "MERGEABLE"
            and review in (None, "APPROVED") and checks in (None, "SUCCESS")):
        return Outcome.DONE, "ready to merge"
    return Outcome.STOP, f"inspect merge state {merge}, review {review}, CI {checks}"


def query_for(numbers):
    fields = "\n".join(f"pr{n}: pullRequest(number: {n}) {{ ...Status }}" for n in numbers)
    return """
        query($owner: String!, $name: String!) {
          repository(owner: $owner, name: $name) {
            %s
          }
        }
        fragment Status on PullRequest {
          headRefName headRefOid baseRefName state isDraft mergeStateStatus mergeable
          reviewDecision statusCheckRollup { state }
        }
    """ % fields


def watch(args):
    command = [
        "gh", "api", "graphql", "-F", "owner={owner}", "-F", "name={repo}",
        "-f", "query=" + query_for(args.pr),
    ]
    env = os.environ.copy()
    if args.repo:
        env["GH_REPO"] = args.repo

    previous = {}
    last_lines = None
    deadline = time.monotonic() + args.timeout
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError
        response = subprocess.run(command, env=env, timeout=remaining, stdout=subprocess.PIPE, check=True)
        payload = json.loads(response.stdout)
        if payload.get("errors"):
            raise ValueError(payload["errors"])
        repo = payload["data"]["repository"]
        lines = []
        outcomes = set()
        for n in args.pr:
            pr = repo[f"pr{n}"]
            if not pr:
                raise ValueError(f"cannot read PR #{n}")
            outcome, detail = assess(pr, previous.get(f"pr{n}"))
            outcomes.add(outcome)
            lines.append(f"#{n} ({pr['headRefName']}) [{outcome.value}] {detail}")
        previous = repo
        if lines != last_lines:
            print("\n".join(lines), flush=True)
            last_lines = lines
        if Outcome.STOP in outcomes:
            return 1
        if Outcome.WAIT not in outcomes:
            return 0
        time.sleep(max(0, min(args.interval, deadline - time.monotonic())))


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return number


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Exits with 0 when done, 1 for a blocker, or 2 for a monitoring or usage error.",
    )
    parser.add_argument("pr", type=positive, nargs="+", help="PR numbers, lowest in the stack first")
    parser.add_argument("-R", "--repo", help="OWNER/REPO (default is the current repository)")
    parser.add_argument("--interval", type=positive, default=30, help="seconds between polls (default 30)")
    parser.add_argument("--timeout", type=positive, default=3600, help="total seconds to wait (default 3600)")
    args = parser.parse_args()
    try:
        return watch(args)
    except (subprocess.TimeoutExpired, TimeoutError):
        print(f"Monitoring timed out after {args.timeout} seconds.", file=sys.stderr)
    except subprocess.CalledProcessError as error:
        print(f"Monitoring failed. gh exited with code {error.returncode}.", file=sys.stderr)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        print(f"Monitoring failed. {error}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
