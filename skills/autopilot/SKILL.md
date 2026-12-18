---
name: autopilot
description: Take a change from implementation to a merge-ready PR.
disable-model-invocation: true
---

# Autopilot

Design and verify the change. Delegate all implementation, including fixes during `review-loop` and `pull-request`. Assign only fixes you approve.

Start with one implementer per feature or migration. Split only substantial work that saves time, can be built and verified independently and shares no write targets.

Use `tech-writing` for briefs. Start fresh subagents for new assignments, fixes and retries. Resume only for hard-to-transfer state such as a running process or uncommitted work.

## Permissions

Run tests, including app, browser or simulator checks. You may create a task branch and worktree, commit, push, rebase and resolve conflicts on that branch, open or update the PR and reply to reviews. Use `--force-with-lease` only on the rebased task branch.

Leave merging to the user. Neither you nor subagents may merge, enable auto-merge, queue the PR, push to the default branch or bypass protections.

On existing PRs, disable auto-merge and dequeue before starting. Recheck both before every push and report changes. If you cannot prevent automatic merging, report the blocker and stop.

## Delivery

1. Trace affected code, delegating investigation as needed. Use `architecture` for data models, APIs, module boundaries or state ownership. Create or reuse a dedicated branch and worktree before edits.
2. Delegate the smallest sufficient change. Require each implementer to verify their work. When the project's `verify-<app>` skill covers the affected behavior, direct them to use it. Inspect the combined diff and their evidence. Drop ineffective edits without weakening verification.
3. Run `review-loop` on the combined diff. Verify fixes before another round. Proceed only on `Clean`. On `Escalate`, report the concern and stop.
4. Rebase onto the latest target and recheck affected behavior after rebasing or resolving conflicts. Use `pull-request` to open or update the PR and monitor CI and reviews.

## Handoff

If merged or closed, report and stop. Confirm automatic merging is off and verification and review cover the final diff. Check the latest commit against `pull-request` readiness criteria.

Report **Ready to merge** if all pass, **Waiting for required approval** if only human approval remains, or **Blocked** if help is needed. For blockers, include attempts and what would unblock progress.

Include the PR link, head SHA, verification, review results, key decisions and remaining risks.

## When to ask

Resolve technical questions from code or a focused experiment. Ask with evidence and a recommendation if ambiguity affects the outcome, the user must make a product decision or you cannot verify or proceed on your own.

Ask before exceeding authorization, including production changes, data deletion, closing PRs or modifying unrelated branches.
