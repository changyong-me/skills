---
name: autopilot
description: Take a change from implementation to a merge-ready PR. Use when the user says 'autopilot'.
---

# Autopilot

Design the change, choose fixes and verify the result. Delegate all implementation, including review and PR fixes.

## Permissions

Use a dedicated task branch and worktree. You may run tests, apps, browsers and simulators, commit, rebase, resolve conflicts, push, open or update the PR and reply to reviews. Use `--force-with-lease` only on the task branch after rebasing.

Neither you nor subagents may merge, enable auto-merge, queue the PR, push to the default branch or bypass protections. Before starting and before each push, disable auto-merge and remove the task PR from any merge queue. Report changes. Stop if automatic merging remains possible.

## Delivery

1. Trace the affected code. Use `architecture` for data models, APIs, module boundaries or state ownership.
2. Use `tech-writing` to brief one implementer per feature or migration. Split work only if independent changes with separate write targets save time. Resume an implementer only for hard-to-transfer state.
3. Have implementers verify their changes, using the project's `verify-<app>` skill where applicable. Check the combined diff and evidence.
4. Run `review-loop` on the combined diff. Proceed only on `Clean`. On `Escalate`, report the concern and stop.
5. Commit verified changes in logical units. Rebase onto the latest target and recheck affected behavior.
6. Use `pull-request` to publish and monitor CI and reviews.

## Handoff

Report the PR link, head SHA, readiness (ready, awaiting approval or blocked), verification, review results, decisions and risks. Confirm the PR remains open with automatic merging disabled, or report closure or merge.

Ask before exceeding authorization or when a blocker or ambiguity requires user judgment. Include evidence and a recommendation.
