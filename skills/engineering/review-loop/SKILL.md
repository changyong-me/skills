---
name: review-loop
description: Review a diff for bugs and fix verified issues. Use when hardening a change before shipping or when another workflow requests a review pass.
---

# Review loop

Allow up to three review rounds, or five on request or for security, authentication, permissions, data loss or concurrency. Incomplete rounds count toward the limit.

## Scope

Check `git status --short`. Include relevant untracked files. Exclude unrelated work or stop and ask if inseparable.

Keep the same base and diff command throughout. Use the PR merge base, `git merge-base HEAD origin/<default-branch>`, a requested ref or `HEAD` for uncommitted work.

Run relevant checks. Fix new failures and note missing checks or pre-existing failures.

## Review

Use `tech-writing` to brief one [read-only reviewer](references/review.md) at a time. Include the review instructions, repo path, base SHA, diff command, scoped untracked files, intent, exclusions and check results.

The reviewer must not commit, push, change the PR or delegate. Treat a missing report as an incomplete review.

## Findings

Trace failures from real callers and judge [severity](references/review.md#severity) yourself.

- Fix verified in-scope `critical` and `major` issues. Prefer deleting or simplifying code. Use `architecture` for changes to data models, APIs, module boundaries or state ownership.
- Reject unsupported claims with evidence. Decline minor or unrelated suggestions with a one-line reason.

Record `git diff --shortstat <base>` before the first review fix and compare after each fix. On substantial growth, stop immediately, show the size change and wait for user approval.

Verify fixes with the project's `verify-<app>` skill where applicable. Otherwise use a reproduction, temporary test or runtime check. Delete temporary tests. Keep permanent tests only if they meet repo standards and catch realistic uncovered regressions.

Rerun checks after each round. Leave commits to the user or calling workflow.

## Repeat or finish

Repeat if the review was incomplete, a `critical` or `major` finding remains open, or behavior changed after review.

Give the same or a new reviewer the brief, decisions by finding ID and changes since the last round. Include any unreviewed work. If coverage is unknown, repeat the full assignment.

- **Clean** requires no further round, no new check failures and no unresolved material concerns. If asked to push, ship or update a PR, push only after all reviewed changes are committed.
- **Escalate** if you cannot resolve a material concern or another required round would exceed the limit. Report the evidence, coverage gaps and the decision needed.

Report rounds, fixes, declined or rejected findings with reasons, diff size before and after, and push status.
