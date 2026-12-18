---
name: pull-request
description: Pull request workflow from creation to merge. Use when writing, opening, updating, babysitting, or merging a pull request.
---

# Pull request

Follow [PR writing](references/writing.md) for titles and descriptions. Keep text-only requests unpublished and status requests read-only. Commit, push and reply only as authorized.

Before each push, verify changes with the project's `verify-<app>` skill where applicable. Otherwise run checks, exercise the app or repeat the same steps before and after a bug fix.

## Open or update

Reuse an open PR matching the head repository, branch and base. For closed PRs, report and stop. Preserve author edits and draft status unless asked otherwise.

For description edits, use the published diff and leave the branch alone. For code changes or new PRs, fetch the base and check `git diff <base>...HEAD` and `git status --short` for omissions and unrelated work.

Check text, logs and attachments for sensitive data. Verify the published base, head and changes. After a timeout, check what landed before retrying. Return the link unless asked to monitor or merge.

## Monitor

If merged, closed or superseded, report and stop. Close only on request.

Inspect the diff, checks, reviews and all unresolved threads. Fix only material in-scope issues verified on the current head. Reopen rejected findings only on new evidence.

Compare CI logs with the base to isolate regressions from flaky or existing failures. Fix regressions and report persistent blockers. Use `architecture` for changes to data models, APIs, module boundaries or state ownership.

If review fixes substantially increase the PR diff, stop immediately, show the size change and wait for user approval. After each push, rerun affected checks on the new head.

In replies, link the fix and explain verification or justify rejection. Resolve threads only with permission.

## Wait for changes

Check [readiness](#merge-readiness) after each pass. If ready, return the link unless asked to merge. Stop and report any required human action.

Use one watcher per PR. Stay quiet between meaningful changes and stop watching at handoff.

Without a watcher, run [`scripts/pr-wait <pr-url>`](scripts/pr-wait) from the skill directory before inspection. It needs Python 3 and authenticated GitHub CLI. To wait, add `--since <token>` with the last returned token. Reread the PR even if the token is unchanged.

## Merge readiness

Fetch the base. If the branch is behind, has conflicts or new base commits touched PR files since the last green run, update per repo conventions. Review the updated diff and rerun checks. Stop for missing permissions or conflicts requiring a decision.

- GitHub confirms the PR is open, ready for review and mergeable into the intended base.
- Direct verification covers the current diff. Required checks passed on the latest commit. If none appear, confirm requirements.
- Required bot reviews and approvals are complete. No material findings, blocking threads or human change requests remain open.

## Merge

Merge only on explicit request. [Wait](#wait-for-changes) for checks and reviews. Review intervening commits and recheck readiness immediately before merging.

Respect branch protections and the repo's merge method. Match the verified SHA with `gh pr merge <pr-url> --match-head-commit <sha>` or equivalent. Recheck readiness if the head changes.

Follow queued PRs until merged or dequeued. Report the PR link and merge commit once GitHub confirms the intended base received the merge. Otherwise report closure or queue exit.

After merge, remove only task-created worktrees and branches confirmed unused and unchanged from the merged head. Remove the worktree first.
