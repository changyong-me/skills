---
name: pull-request
description: Pull request workflow from creation to merge. Use when writing, opening, updating, babysitting, or merging a pull request.
---

# Pull request

If the user only wants a title or description, follow [Writing a pull request](references/writing.md) and return the text without publishing it.

For an existing PR, confirm the repository, base branch, and head commit. Stay read-only for status requests. Commit, push, and post replies only as authorized.

## Open or update a pull request

Reuse an open PR from the same head repository and branch into the intended base. If the user asked to update a closed PR, report its status and stop.

For a new PR or a code update, fetch the base and inspect `git diff <base>...HEAD` alongside `git status --short`. Confirm the branch includes all requested changes and no unrelated commits.

Before pushing, run covering checks and verify the result directly. Exercise the feature as a user would or inspect the output. For bug fixes, run the same reproduction steps before and after the fix. Green CI alone doesn't prove the change works.

Follow [Writing a pull request](references/writing.md) for the title and body. For a description edit, use the published diff and leave the branch alone. Preserve the author's edits and the PR's draft status unless asked to change them.

Check the text, logs, and attachments for secrets and private details. Open or update the PR, then read it back to verify the base, head, and published changes. After a timeout, check what landed before retrying.

Return the PR link and stop unless the user also asked you to babysit or merge it.

## Babysit a pull request

If the PR has merged, closed, or been superseded by another PR, report what happened and stop. Close a PR only on request.

Before waiting, read the current diff, checks, reviews, and unresolved threads, including older comments that still apply to the latest commit.

### Decide what needs fixing

Treat each finding as a hypothesis. You have the final say on what to fix. Trace the reported failure from a real caller or supported use case on the current head.

Fix only verified, material problems within scope. Leave speculative edge cases, optional tests, and unrelated improvements out of the diff. Treat rejected findings as closed unless new evidence overturns your decision.

For CI failures, inspect the failing step's logs and compare results with the base branch. Fix failures introduced by this PR. Retry once if the logs indicate a transient failure. Report persistent infrastructure or baseline failures that block the PR.

Reproduce the failure and apply the smallest root-cause fix. If the fix changes the data model, API, or state ownership, consult the `architecture` skill. Verify the fix before pushing. After each push, check the new head and rerun any checks affected by the change.

When authorized to reply, link to the commit and explain how you verified the fix, or state why you declined the suggestion. Resolve threads only with permission and leave human sign-off to the reviewer.

### Wait for changes

Check [merge readiness](#check-merge-readiness) after each pass. If the PR is ready, return the link and stop unless the user also requested a merge.

If only human approval, a draft status change, or a decision remains, report what's needed and stop. If draft status blocks the remaining checks or reviews, name them and stop.

Use one watcher per PR to wait for the checks and automated reviews the repository requires. If no watcher is available, run [`scripts/pr-wait`](scripts/pr-wait) from the skill directory with Python 3 and an authenticated GitHub CLI.

1. Run `scripts/pr-wait <pr-url>` before inspecting the PR to get a snapshot token.
2. If you still need to wait, run `scripts/pr-wait <pr-url> --since <token>`. It prints a token when the snapshot changes or five minutes pass. Some changes, like a reviewer resolving a thread, can leave the token unchanged.
3. Read the live PR again and use the returned token for the next wait. If the watcher fails, check the error before restarting it.

Stay quiet between meaningful changes. Stop watching when you hand off.

## Check merge readiness

Fetch the base branch and verify all of the following against the current PR head on GitHub.

- The PR is open, ready for review, and targets the intended base.
- GitHub confirms the branch can merge cleanly. No base commits since the last successful run touched the PR's files.
- Direct verification covers the current diff and all required checks have passed. If no checks appear, confirm whether the repository requires any.
- All required automated reviews have finished. A bot's advisory finding doesn't block the merge once you've rejected it with evidence.
- All material findings and blocking conversations are resolved, required approvals are in place, and no human reviewer still requests changes.

Update the branch if GitHub reports it as behind or conflicting, or if new base commits touched the PR's files since the last successful run. Follow the repository's usual method. If you lack permission or a conflict requires a decision, stop and report the blocker. Review the updated diff and rerun checks on the new head.

## Merge the pull request

Merge only on explicit request. If required checks or reviews are still running, [wait for changes](#wait-for-changes). Recheck readiness immediately before merging and review any commits pushed since the last check.

Use the repository's merge method without bypassing branch protections. Match the verified head SHA with `gh pr merge <pr-url> --match-head-commit <sha>` or its equivalent. If the head changes, repeat the readiness check.

Follow a queued PR until it merges or leaves the queue. Report success only after GitHub confirms the merge into the intended base. Include the PR link and merge commit. If the PR closes or leaves the queue unmerged, report what happened.

## Clean up after merge

Clean up only what this task created. Skip cleanup and explain why if any of these conditions apply.

- The worktree has uncommitted changes.
- A remaining task branch no longer points to the merged PR's head SHA.
- Another session or PR still needs the branch or worktree.

Otherwise, remove the linked worktree, then delete any remaining local and remote task branches.
