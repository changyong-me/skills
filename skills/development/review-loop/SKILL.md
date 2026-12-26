---
name: review-loop
description: Get an independent code review and fix confirmed issues. Use when the user or a workflow requests a review loop.
---

# Review loop

Ask one independent subagent at a time to review your changes before or after opening a PR. Don't push during the loop. If review fixes start to expand the diff substantially, stop immediately and ask the user before continuing.

Run up to three rounds. Allow up to five for security, authentication, permissions, data loss or concurrency, or when the user asks.

## Set the scope

Run `git status --short` and exclude unrelated changes. If they overlap with the work under review, stop and ask the user.

For uncommitted changes alone, use `HEAD` as the base. Otherwise, run `git fetch origin` and use `git merge-base HEAD origin/<base-branch>`. Run the relevant checks and record the initial diff size with `git diff --shortstat <base>`.

## Brief the reviewer

Send the [review instructions](references/review.md) with the absolute repository path, base commit, paths in scope and exclusions. Describe the intent in one or two sentences. Include check results, noting any missing checks or existing failures.

## Handle findings

Check each finding against the code and judge its [severity](references/review.md#severity) yourself. Decline `Minor` or out-of-scope findings in one line and note them for follow-up. If you dispute a finding, cite a specific file and line, a test or command output.

Fix only confirmed `Critical` or `Major` issues within scope. Make the smallest change that solves the problem. Prefer deleting or narrowing code over adding helpers, caches or options.

Prove each fix works. Keep a permanent test only if it meets the project's standards. Rerun the checks and `git diff --shortstat <base>`.

## Repeat the review

Repeat only if a `Critical` or `Major` finding remains open or you changed behavior since the last review. Stop early for `Minor` findings alone or edits limited to documentation, comments, formatting or deleting redundant tests.

Give the same or a new reviewer the original brief, decisions and evidence by finding ID, and the diff since the last round.

## Finish

Treat the current diff as approved only when no `Critical` or `Major` findings remain open and no further round is needed.

If the review stalls or you need more rounds than allowed, summarize each side in two or three lines and let the user decide. The round limit never implies approval.

Push only after approval and only when asked. Report the number of rounds, reviewer, diff size before and after, changes made, findings declined and whether you pushed.
