---
name: review-loop
description: Clean up a diff and review it for bugs. Use when hardening a change before shipping or when another workflow requests a review pass.
---

# Review loop

Allow up to three review rounds after cleanup, or five on request or for security, authentication, permissions, data loss or concurrency.

## Scope

Check `git status --short`. Include relevant untracked files. Exclude unrelated work or stop and ask if inseparable.

Keep the same base and diff command throughout. Use the PR merge base, `git merge-base HEAD origin/<default-branch>`, a requested ref or `HEAD` for uncommitted work. Run covering checks, fix new failures and note missing checks and pre-existing failures.

## Cleanup and review

Use `tech-writing` for briefs. Include the linked instructions, repo path, base SHA, diff command, scoped untracked files, intent, exclusions and check results. Subagents must not commit, push, change the PR or delegate.

Have a [cleanup agent](references/deslop.md) edit once. Compare with the original diff and keep only justified edits in scope. Send the cleaned diff to one [read-only reviewer](references/review.md) at a time. An incomplete review cannot count as approval.

After cleanup and each round, rerun checks. Commit each pass's fixes once no new failures remain, unless reviewing only uncommitted work or asked not to commit.

## Findings

Trace failures from real callers and judge [severity](references/review.md#severity) yourself.

- Fix verified in-scope `critical` and `major` issues. Prefer deleting or narrowing code. Use `architecture` for changes to data models, APIs, module boundaries or state ownership.
- Reject unsupported claims with evidence. Decline minor or unrelated suggestions with a one-line reason.

Record `git diff --shortstat <base>` before the first review fix and compare after each fix. On substantial growth, stop immediately, show the size change and wait for user approval.

Verify fixes with the project's `verify-<app>` skill where applicable. Otherwise use a reproduction, temporary test or runtime check. Delete temporary tests. Keep permanent tests only if they meet repo standards and catch realistic uncovered regressions.

## Repeat or finish

Repeat only for open `critical` or `major` findings or changes affecting behavior since review. Give the same or a new reviewer the brief, decisions by finding ID and changes since the last round.

- **Clean** requires no further round, no new check failures and no unresolved material concerns. Only then push if asked to push, ship or update a PR.
- **Escalate** if you cannot resolve a material concern or need another round beyond budget. Show evidence and the decision needed.

Report rounds, fixes, declined or rejected findings with reasons, diff size before and after, and push status. Count removed comments and suppressions, justify exceptions and flag unenforced constraints and risks.
