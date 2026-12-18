---
name: review-loop
description: Clean up a diff and review it for bugs. Use when hardening a change before shipping or when another workflow requests a review pass.
---

# Review loop

Allow up to three review rounds after cleanup, or five on request or for security, authentication, permissions, data loss or concurrency.

## Set scope

Run `git status --short`. Include relevant untracked files and exclude unrelated work. If paths can't separate them, stop and ask.

Use one base and diff command throughout. Choose the PR merge base, `git merge-base HEAD origin/<default-branch>`, a requested ref or `HEAD` for uncommitted changes only. Confirm there's a diff.

State intent and exclusions in one or two sentences. Run covering checks, fix new failures and record the baseline, missing checks and existing failures.

## Each pass

Use `tech-writing` to brief a fresh subagent for cleanup and each review round. Supply the linked brief, repo path, base SHA, diff command, scoped untracked files, intent, exclusions and check results. Forbid commits, pushes, PR changes and further delegation.

Wait without polling or editing scoped files. On timeout, error or empty reply, cancel, confirm termination and check for partial edits before retrying with the current log.

After each pass, commit its fixes once checks show no new failures against baseline. Skip commits if reviewing only uncommitted work or asked not to commit.

## Clean up once

Save the scoped diff before the [cleanup agent](references/deslop.md) edits. Compare against it, retain justified in-scope edits and rerun affected checks. Fix regressions and recheck. Refresh the diff.

## Review

Start one [read-only reviewer](references/review.md) per round. The first round covers the full cleaned diff. Track ID, severity, status and evidence per finding.

Trace failures from real callers or supported uses. Decide [severity](references/review.md#severity) yourself.

- **Fix** verified in-scope `critical` and `major` issues. Prefer deletion or narrowing over guards, locks, caches or options. Consult `architecture` for changes to data models, APIs, module boundaries or state ownership.
- **Reject** unsupported claims with code, test or command evidence.
- **Decline** minor or unrelated suggestions with a one-line reason.

Before the first review fix, record `git diff --shortstat <base>`. Compare after every fix. On substantial growth, stop immediately, show the size change and wait for user approval.

Use the project's `verify-<app>` skill to reproduce and verify fixes for behavior it covers. Otherwise prove the fix by reproduction, temporary test or runtime check. Remove temporary tests. Keep a permanent test only if it meets repo standards and catches a realistic regression existing tests miss.

Update the log, trim excess and rerun covering checks on the final diff.

## Repeat or finish

Repeat for open `critical` or `major` findings or implementation changes since review. Trimming redundant tests or changing comments, docs or formatting alone doesn't count. Within budget, send the log, current diff against the same base and changes since review keyed by finding ID.

- **Clean** requires no further round, no new check failures and no unresolved material concerns. Only then push if asked to push, ship or update a PR.
- **Escalate** if a material concern cannot be resolved or another round would exceed the budget. Show evidence and the decision needed.

Report cleanup, rounds, before and after diff sizes, push status, fixes and reasons for rejections or declines. Count removed comments and suppressions, justify exceptions and identify unenforced constraints and risks.
