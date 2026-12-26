#!/usr/bin/env python3
"""Watch one GitHub pull request and report the first blocker or readiness."""

import argparse
import json
import math
import re
import subprocess
import time


PR_FIELDS = (
    "state,mergedAt,headRefName,headRefOid,baseRefName,"
    "isDraft,mergeable,mergeStateStatus,reviewDecision"
)
PR_STATES = {
    "state": ("OPEN", "MERGED", "CLOSED"),
    "mergeable": ("MERGEABLE", "CONFLICTING", "UNKNOWN"),
    "mergeStateStatus": (
        "BEHIND", "BLOCKED", "CLEAN", "CONFLICTING", "DIRTY",
        "DRAFT", "HAS_HOOKS", "UNKNOWN", "UNSTABLE",
    ),
    "reviewDecision": ("APPROVED", "CHANGES_REQUESTED", "REVIEW_REQUIRED", None),
}
CHECK_FIELDS = "name,state,description,link,workflow,bucket"
THREADS_AND_HEAD = """
reviewThreads(first: 100, after: $endCursor) {
  nodes {
    id isResolved
    comments(first: 1) {
      nodes { url path line }
    }
  }
  pageInfo { hasNextPage endCursor }
}
commits(last: 1) {
  nodes { commit { oid statusCheckRollup { state } } }
}
"""
CHECKS = """
commits(last: 1) {
  nodes {
    commit {
      statusCheckRollup {
        contexts(first: 100, after: $endCursor) {
          nodes {
            ... on CheckRun { name status conclusion detailsUrl }
            ... on StatusContext { context state targetUrl }
          }
          pageInfo { hasNextPage endCursor }
        }
      }
    }
  }
}
"""


def read_pages(target, head, fields):
    owner, repo, number = target
    query = """
    query($owner: String!, $repo: String!, $pr: Int!, $endCursor: String) {
      repository(owner: $owner, name: $repo) {
        pullRequest(number: $pr) { headRefOid %s }
      }
    }
    """ % fields
    data = subprocess.check_output([
        "gh", "api", "graphql", "--hostname", "github.com", "--paginate", "--slurp",
        "-f", f"query={query}", "-f", f"owner={owner}", "-f", f"repo={repo}",
        "-F", f"pr={number}",
    ])
    results = json.loads(data)
    if not results:
        raise ValueError("no PR data returned")
    pages = []
    for result in results:
        if result.get("errors"):
            raise ValueError(result["errors"][0]["message"])
        pr = result["data"]["repository"]["pullRequest"]
        if pr["headRefOid"] != head:
            raise ValueError("PR head changed during the query")
        pages.append(pr)
    return pages


def open_threads(nodes):
    for thread in nodes:
        if not isinstance(thread["isResolved"], bool):
            raise ValueError("invalid thread resolution status")
        if not thread["isResolved"]:
            comments = thread["comments"]["nodes"]
            yield {"id": thread["id"], "firstComment": comments[0] if comments else None}


def check_result(name, state, kind, link="", description="", workflow=""):
    return dict(name=name, reportedState=state, kind=kind, link=link,
                description=description, workflow=workflow)


def cli_check(check):
    if not all(isinstance(check[key], str) for key in ("name", "state", "bucket")):
        raise ValueError("invalid check data")
    state = check["state"].upper()
    bucket = check["bucket"]
    if state in ("ACTION_REQUIRED", "FAILURE", "ERROR"):
        kind = "failed"
    else:
        kind = {"pending": "pending", "pass": "passed", "skipping": "skipped"}.get(bucket, "failed")
    return check_result(check["name"], state, kind, check.get("link", ""),
                        check.get("description", ""), check.get("workflow", ""))


def rollup_check(check):
    if "context" in check:
        name, link, state = check["context"], check["targetUrl"], check["state"]
        if state in ("PENDING", "EXPECTED"):
            return check_result(name, "PENDING", "pending", link)
        kind = "passed" if state == "SUCCESS" else "failed"
        return check_result(name, state, kind, link)

    name, link = check["name"], check["detailsUrl"]
    if check["status"] != "COMPLETED":
        return check_result(name, "PENDING", "pending", link)
    state = check["conclusion"]
    if state == "SUCCESS":
        return check_result(name, state, "passed", link)
    if state in ("NEUTRAL", "SKIPPED"):
        return check_result(name, state, "skipped", link)
    if state != "ACTION_REQUIRED":
        state = "FAILURE"
    return check_result(name, state, "failed", link)


def read_checks(target, head):
    owner, repo, number = target
    result = subprocess.run([
        "gh", "pr", "checks", number, "--repo", f"{owner}/{repo}", "--json", CHECK_FIELDS,
    ], capture_output=True)
    if result.returncode in (0, 1, 8) and result.stdout.strip():
        try:
            checks = json.loads(result.stdout)
            if isinstance(checks, list) and checks:
                return "gh-pr-checks", [cli_check(check) for check in checks]
        except (ValueError, TypeError, KeyError):
            pass

    checks = []
    for page in read_pages(target, head, CHECKS):
        commits = page["commits"]["nodes"]
        if not commits:
            raise ValueError("missing head commit in check results")
        rollup = commits[0]["commit"]["statusCheckRollup"]
        if rollup is not None:
            checks.extend(rollup_check(item) for item in rollup["contexts"]["nodes"])
    if not checks:
        raise ValueError("No PR checks available from gh pr checks or GraphQL")
    return "graphql-rollup", checks


def snapshot(target):
    owner, repo, number = target
    pr = json.loads(subprocess.check_output([
        "gh", "pr", "view", number, "--repo", f"{owner}/{repo}", "--json", PR_FIELDS,
    ]))
    if pr["reviewDecision"] == "":
        pr["reviewDecision"] = None
    for field, values in PR_STATES.items():
        if pr[field] not in values:
            raise ValueError(f"unknown {field}: {pr[field]}")
    if not isinstance(pr["isDraft"], bool):
        raise ValueError("invalid draft status")
    if pr["mergedAt"] or pr["state"] == "MERGED":
        return dict(pr, state="MERGED")
    if pr["state"] == "CLOSED":
        return pr

    head = pr["headRefOid"]
    if not head:
        raise ValueError("missing PR head SHA")
    source, checks = read_checks(target, head)
    thread_pages = read_pages(target, head, THREADS_AND_HEAD)
    threads = []
    for page in thread_pages:
        threads.extend(open_threads(page["reviewThreads"]["nodes"]))
    commit = thread_pages[0]["commits"]["nodes"][0]["commit"]
    if commit["oid"] != head:
        raise ValueError("PR head changed during the query")
    rollup = commit["statusCheckRollup"]
    state = rollup["state"] if rollup else None
    if state not in (None, "ERROR", "EXPECTED", "FAILURE", "PENDING", "SUCCESS"):
        raise ValueError(f"unknown check rollup state: {state}")
    return dict(pr, threads=threads, checkSource=source, checks=checks, headRollupState=state)


def classify(pr, allow_draft=False):
    if pr["state"] == "MERGED":
        return "READY", "merged", 0
    if pr["state"] == "CLOSED":
        return "BLOCKER", "closed-without-merge", 6
    merge = pr["mergeStateStatus"]
    if pr["mergeable"] == "CONFLICTING" or merge in ("DIRTY", "CONFLICTING"):
        return "BLOCKER", "merge-conflicts", 2
    if pr["threads"]:
        return "BLOCKER", "review-threads", 3
    outcomes = {check["kind"] for check in pr["checks"]}
    refused = merge == "BLOCKED" and pr["headRollupState"] in ("ERROR", "FAILURE")
    if "failed" in outcomes or refused:
        return "BLOCKER", "failing-checks", 4
    if pr["isDraft"] and not allow_draft:
        if "pending" in outcomes:
            return "WAITING", "pending-checks", 0
        return "BLOCKER", "draft-pr", 6
    if pr["reviewDecision"] == "CHANGES_REQUESTED":
        return "BLOCKER", "changes-requested", 6
    if "pending" in outcomes:
        return "WAITING", "pending-checks", 0
    return "READY", None, 0


def watch(target, args):
    deadline = time.monotonic() + args.timeout if args.timeout else None
    errors = 0
    while True:
        delay = args.interval
        try:
            pr = snapshot(target)
        except FileNotFoundError:
            raise SystemExit("Install and authenticate the GitHub CLI (gh).") from None
        except (subprocess.SubprocessError, ValueError, KeyError, TypeError, IndexError) as error:
            errors += 1
            if errors >= args.max_query_errors:
                print(json.dumps({"kind": "BLOCKER", "reason": "status-query", "error": str(error)}))
                return 7
            delay = min(max(args.interval, 60) * 2 ** (errors - 1), 300)
            result = dict(kind="RETRY", error=str(error), consecutiveFailures=errors, retryInSeconds=delay)
        else:
            errors = 0
            kind, reason, code = classify(pr, args.allow_draft)
            result = {"kind": kind, "reason": reason, **pr}
            if kind != "WAITING":
                print(json.dumps(result))
                return code

        print(json.dumps(result), flush=True)
        if deadline:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                print(json.dumps({"kind": "TIMEOUT", "reason": result.get("reason", "status-unavailable")}))
                return 5
            delay = min(delay, remaining)
        time.sleep(delay)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="https://github.com/OWNER/REPO/pull/NUMBER")
    parser.add_argument("--allow-draft", action="store_true", help="allow a draft PR to be ready")
    parser.add_argument("--max-query-errors", type=int, default=5, help="consecutive query error limit")
    parser.add_argument("--interval", type=float, default=60, help="seconds between polls")
    parser.add_argument("--timeout", type=float, default=0, help="seconds to wait, 0 for no limit")
    args = parser.parse_args()
    target = re.fullmatch(r"https://github\.com/([\w.-]+)/([\w.-]+)/pull/([1-9]\d*)/?", args.url)
    if not target:
        parser.error("expected https://github.com/OWNER/REPO/pull/NUMBER")
    if not math.isfinite(args.interval) or not math.isfinite(args.timeout):
        parser.error("expected finite seconds")
    if args.interval <= 0 or args.timeout < 0 or args.max_query_errors < 1:
        parser.error("expected a positive interval and error limit and a nonnegative timeout")
    return watch(target.groups(), args)


if __name__ == "__main__":
    raise SystemExit(main())
