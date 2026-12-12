---
name: pull-request
description: Use when writing, opening, updating, babysitting, or merging a pull request.
---

# Pull request

If the user only wants a title or description, follow [Writing a pull request](references/writing.md) and return the text without publishing it.

For an existing PR, confirm the repository, base branch, and head commit.

If the user only wants status updates, leave the PR untouched. Commit, push, and post replies only as authorized.

## Open or update a pull request

Before opening a PR, check whether there's already one from the same repository and branch into the intended base. If it's open, use it. If the user asked you to update a PR that's already closed, tell them what happened and stop.

For a new PR or a code update, fetch the base and read `git diff <base>...HEAD` alongside `git status --short`. Make sure everything the user asked for is on the branch and no unrelated commits slipped in.

Before pushing, run the checks that cover the change and verify the result directly. Try the feature as a user would or inspect the output. For a bug fix, try the same steps before and after the fix. Green CI alone doesn't tell you whether the change works.

Follow [Writing a pull request](references/writing.md) for the title and body. For a description edit, use the published diff and leave the branch alone. Preserve the author's edits and the PR's draft status unless asked to change them.

Check the text, logs, and attachments for secrets and private details. Open or update the PR, then read it back to verify the base, head, and published changes. If the request timed out, check what landed before retrying.

Return the PR link and stop unless the user also asked you to babysit or merge it.

## Babysit a pull request

If the PR has merged, closed, or become unnecessary because another PR solved the problem, tell the user and stop. Only close the PR if they ask you to.

Before you wait for anything new, read the diff, checks, reviews, and unresolved threads. An older comment can still apply to the latest commit.

### Decide what needs fixing

Treat review comments as hypotheses. You decide what to fix. Can you trigger the failure on the latest commit? Trace the code from a real caller or a supported use case to find out.

A PR can grow one small suggestion at a time. Fix only problems that matter within the scope of this PR. Leave speculative edge cases, optional tests, and unrelated improvements out of the diff. Only revisit a rejected finding if new evidence gives you reason to reconsider.

When a check fails, read the logs for the failing step. Does it also fail on the base branch? Fix failures this PR introduced. Retry once if the logs point to a temporary problem. If a failure on the base branch or a problem with CI itself keeps blocking the PR, tell the user.

Reproduce the failure and make the smallest fix that addresses its cause. If the fix changes the data model, API, or ownership of state, consult the `architecture` skill.

Verify the fix before pushing. Once you've pushed, check the latest commit. If the fix changed something you'd already tested, test it again.

If you have permission to reply, link to the commit that fixed the problem and explain how you verified it, or say why you declined the suggestion. Resolve threads only with permission. If a reviewer needs to sign off, leave that to them.

### Wait for changes

Check [merge readiness](#check-merge-readiness) after each pass. If the PR is ready, send the link and stop unless the user also requested a merge. If only human approval, a draft status change, or a decision remains, report what's needed and stop.

If the remaining checks or reviews can't start while the PR is a draft, tell the user which ones are blocked and stop.

Use one watcher per PR to wait for the checks and automated reviews the repository requires. If you have no PR watcher, run [`scripts/pr-wait`](scripts/pr-wait) from the skill directory with Python 3 and an authenticated GitHub CLI.

1. Run `scripts/pr-wait <pr-url>` before inspecting the PR to get a snapshot token.
2. If you still need to wait, run `scripts/pr-wait <pr-url> --since <token>`. It prints a token when the snapshot changes or five minutes pass. Some changes, like a reviewer resolving a thread, can leave the token unchanged.
3. Read the live PR again and use the returned token for the next wait. If the watcher fails, check the error before restarting it.

Stay quiet between meaningful changes. Stop watching when you hand off.

## Check merge readiness

Fetch the base branch and check the PR on GitHub. The latest commit is ready to merge when all of these are true.

- The PR is open, ready for review, and targets the right branch.
- GitHub says the branch can merge cleanly. Since the last successful run, no one has changed the same files on the base branch.
- You've verified what the PR now does. All required checks have passed. If you can't see any checks, find out whether the repository requires them.
- Every automated review the repository requires has finished. A bot's advisory finding doesn't block the merge once you've rejected it with evidence.
- You've addressed the issues that matter and resolved any blocking conversations. The PR has all required approvals. No human reviewer is still asking for changes.

If the branch is behind or has conflicts, bring it up to date. Do the same if the base branch changed any of the PR's files since the last successful run.

Follow the repository's usual practice for updating the branch. If you need permission or a decision on a conflict, stop and tell the user what you need. Once you've updated the branch, review the diff and repeat the checks on the new commit.

## Merge the pull request

Only merge if the user explicitly asked you to. If required checks or reviews are still running, [wait for changes](#wait-for-changes). Check readiness again just before merging. If someone has pushed since you last checked, review what changed.

Use the repository's usual merge method. Never bypass branch protections. Make sure you merge the exact commit you verified, for example with `gh pr merge <pr-url> --match-head-commit <sha>`. If the head has changed, check readiness again.

If the repository uses a merge queue, follow the PR until it merges or leaves the queue. Report success only after GitHub confirms the merge into the intended base. Include the PR link and merge commit. If the PR closes without merging or leaves the queue unmerged, report what happened.
