---
name: pull-request
description: Pull request workflow from creation to merge. Use when writing, opening, updating, babysitting, or merging a pull request.
---

# Pull request

For title or description drafts, follow [PR writing](references/writing.md) without publishing. For existing PRs, confirm repository, base and head SHA. Stay read-only for status requests. Commit, push and reply only as authorized.

Verify every change before pushing, including review fixes. Use the project's `verify-<app>` skill when it covers the affected behavior. Otherwise run relevant checks, reproduce the bug before and after the fix or exercise the app.

## Open or update

Reuse open PRs matching head repository, branch and intended base. For requested updates to closed PRs, report and stop.

For new PRs or code updates, fetch the base and inspect `git diff <base>...HEAD` and `git status --short` for omissions and unrelated commits.

Follow [PR writing](references/writing.md). For description edits, use the published diff and leave the branch alone. Preserve author edits and draft status unless asked otherwise.

Check text, logs and attachments for private data and secrets. Publish and read back the base, head and changes. After timeouts, check what landed before retrying. Return the link and stop unless asked to monitor or merge.

## Monitor

If merged, closed or superseded, report and stop. Close only on request.

Before waiting, inspect the current diff, checks, reviews and unresolved threads, including older comments that still apply.

### Respond to findings

Trace failures from real callers or supported uses on the current head. Fix only verified material issues in scope. Skip speculation, optional tests and unrelated improvements. Reopen rejected findings only on new evidence.

Compare failing CI logs with the base to distinguish PR regressions from flaky checks and existing failures. Fix regressions and report persistent blockers.

Consult `architecture` for changes to data models, APIs, module boundaries or state ownership. After each push, check the new head and rerun affected checks.

When authorized to reply, link the fix commit and explain verification, or justify rejection. Resolve threads only with permission. Leave human sign-off to reviewers.

### Wait for changes

Check [readiness](#merge-readiness) after each pass. If ready, return the link and stop unless asked to merge. If progress requires human action, stop and report what's needed. Name checks or reviews blocked by draft status.

Use one watcher per PR for required checks and automated reviews. If unavailable, use [pr-wait](scripts/pr-wait) from the skill directory with Python 3 and authenticated GitHub CLI.

1. Before inspecting, get a token with `scripts/pr-wait <pr-url>`.
2. If waiting is necessary, run `scripts/pr-wait <pr-url> --since <token>`. It returns a token on change or after five minutes.
3. Reread the live PR even if the token is unchanged. Thread resolutions can go undetected. Reuse the returned token. Diagnose errors before restarting.

Stay quiet between meaningful changes and stop watching at handoff.

## Merge readiness

Fetch the base and verify on GitHub for the current head.

- Open, ready for review and targeting the intended base.
- Cleanly mergeable. No base commit touched PR files since the last successful run.
- Direct verification covers the diff. Required checks passed. If none appear, confirm requirements.
- Required automated reviews finished. Advisory findings rejected with evidence don't block merging.
- Material findings and blocking conversations resolved, required approvals obtained and no human change requests outstanding.

Update the branch per repo conventions if it conflicts, falls behind or new base commits touch PR files since the last successful run. Stop and report missing permission or conflicts requiring a decision. Review the updated diff and rerun checks.

## Merge

Merge only on explicit request. [Wait](#wait-for-changes) for pending checks and reviews. Immediately before merging, review intervening commits and recheck readiness.

Follow repository merge policy and branch protections. Pin the verified SHA with `gh pr merge <pr-url> --match-head-commit <sha>` or equivalent. Recheck readiness if the head changes.

Follow queued PRs until merged or dequeued. Report success only after GitHub confirms the intended base received the merge. Include the PR link and merge commit. Report closures or queue exits without merge.

## After merge

Clean up only what this task created. Confirm the worktree and branches are unused and unchanged from the merged head before removing the worktree, then the branches.
