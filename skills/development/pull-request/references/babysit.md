# Babysit a PR

## Wait for changes

Stop watching merged, closed or superseded PRs. If another PR replaces this one, report it and ask before closing the original unless already authorized.

Use one watcher per PR and never write a polling or sleep loop. Use the built-in watcher if available. Otherwise, run [`scripts/pr-wait.py <pr-url>`](../scripts/pr-wait.py) from the skill directory with an authenticated GitHub CLI. Save the token before inspecting the PR.

Handle current checks and reviews, then [check readiness](#check-readiness). Wait only if CI or a required review is pending. To wait with the script, rerun it with `--since <latest-token>`.

After each wait, recheck the PR and review threads even if the token is unchanged. Stay quiet unless action is needed. Stop watching before handing off, reporting a blocker or asking the user a question.

## Handle CI and reviews

Act only on checks and comments newer than the latest push. Distinguish regressions from flaky checks. Verify each bot finding against the code before changing anything. When dismissing a false positive or low-value suggestion, explain why in a reply and resolve the thread.

If a fix would substantially expand the PR, stop and ask the user first. Otherwise, fix confirmed bugs even when the review is advisory. Prefer deleting or narrowing code. Verify each fix and keep permanent tests only if they meet project standards.

## Check readiness

Fetch the base branch. Rebase if the PR is behind, has conflicts or touches files changed by new base commits.

- **CI.** Use the base branch's required checks or, if none, all CI checks except those from review bots. Treat CI as pending if no applicable checks appear or any are missing or incomplete. Two consecutive polls must show the same checks and results, all passed or skipped.
- **Reviews.** Confirm that the PR meets the repository's review requirements and all threads are resolved. Don't wait for advisory reviews. If unresolved threads are the only remaining blockers, stop watching and report their URLs.

When the latest commit meets both requirements, stop watching and report that the PR is ready. Merge only on explicit request.
