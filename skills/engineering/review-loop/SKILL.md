---
name: review-loop
description: Clean up a diff and review it for bugs. Use when hardening a change before shipping or when another workflow requests a review pass.
---

# Review loop

Clean up the diff once. Then have one reviewer check the change for bugs. You decide which findings to fix and verify the result.

## Budget

Allow up to three review rounds after cleanup. Raise the limit to five if the user asks or the change involves security, authentication, permissions, data loss, or concurrency.

## Running each pass

Use `tech-writing` for task briefs. Start a fresh subagent for cleanup and for each review round. Give it the linked brief, repository path, base SHA, diff command, untracked files in scope, intent, exclusions, and current check results. Tell it not to commit, push, change the PR, or start subagents.

Wait without polling or editing the scoped files. On a timeout, error, or empty reply, cancel the agent and confirm it stopped. Check for partial edits before retrying the same pass with the current log.

After cleanup and each review round, commit the fixes from that pass once checks show no new failures against the baseline. Leave them uncommitted if you're reviewing only uncommitted changes or the user asked you not to commit.

## 1. Set the scope

Run `git status --short`. Exclude unrelated changes. If you can't separate them by path, stop and ask.

Pick a base commit and reuse the same diff command throughout. Use the PR's merge base, `git merge-base HEAD origin/<default-branch>`, a user-specified ref, or `HEAD` for uncommitted changes only. Include untracked files in scope and confirm there's a change to review.

State the intent and what's out of scope in one or two sentences. Run covering checks and fix failures introduced by the change. Record the baseline, including any missing checks and pre-existing failures.

## 2. Deslop

Capture the scoped diff, then have the [cleanup agent](references/deslop.md) edit the files directly. Run cleanup once, before the first review.

Compare the result with the pre-cleanup diff. Keep only justified changes in scope and rerun the affected checks. If cleanup introduced a regression, fix it and rerun the checks. Refresh the diff before handing it to the reviewer.

## 3. Review

Start one [read-only reviewer](references/review.md). The first round covers the full cleaned diff. Track each finding by ID, severity, status, and evidence.

## 4. Answer findings

Trace each reported failure from a real caller or supported use case. Judge [severity](references/review.md#severity) yourself.

- **Fix** verified `critical` and `major` issues in scope. Prefer deleting or narrowing code over adding guards, locks, caches, or options. Use `architecture` for changes to the data model, API, or ownership of state.
- **Reject** unsupported claims with evidence from the code, a test, or command output.
- **Decline** minor or out-of-scope suggestions. Record the reason in one line.

Prove each behavioral fix with a reproduction, temporary test, or runtime check. Keep a permanent test only if it meets the repo's testing standards and catches a realistic regression that existing checks miss. Remove temporary tests.

Record the scoped diff size with `git diff --shortstat <base>` before the first review fix. After each fix, compare the current size with that baseline. If the diff has grown substantially, stop immediately. Show the user the size change and wait for approval to continue.

Update the log, trim unnecessary changes, and rerun covering checks on the final diff.

## 5. Decide whether to review again

Run another round if a `critical` or `major` finding remains open or the implementation changed since the last review. Trimming redundant tests or editing comments, docs, or formatting alone doesn't trigger a round.

If a round is needed and budget remains, return to step 3. Include the log, the current diff against the same base, and the changes since the last review with the IDs they address.

## 6. Stop and report

- **Clean** means no further round is needed, checks show no new failures against the baseline, and you have no unresolved material concerns.
- **Escalate** if you can't resolve a material concern or need another round after exhausting the budget. Show the evidence and explain what the user needs to decide.

Push only after a clean review and only if the user asked to push, ship, or update a PR.

Report the cleanup, review rounds, diff size before and after, and push status. Include the number of comments and suppressions removed, the exceptions that justified keeping others, and any unenforced constraints and their risks. List the fixes and explain rejected or declined findings.
