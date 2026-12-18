---
name: autopilot
description: Take a change from implementation to a merge-ready PR.
disable-model-invocation: true
---

# Autopilot

Take the user's change through implementation, verification, and review. Leave the PR open and ready for the user to merge.

You design the change and verify the result. Delegate all implementation work to subagents, including fixes during `review-loop` and `pull-request`. You have the final say on what to fix. Pass only the findings you accept to the implementer.

Start with one implementer per feature or migration. Would splitting the work actually save time? If so, split off only substantial pieces that can be built and verified independently without writing to the same files or shared resources.

Use `tech-writing` for task briefs. Start a fresh subagent for each new assignment, round of fixes, or retry. Resume a subagent only when the work depends on state that's hard to transfer, such as a running process or uncommitted changes in its checkout.

## Permissions

You can run the tests you need to verify the change, including running the app and using a browser or simulator.

You can create a branch and worktree for the task, commit, push, rebase, and resolve conflicts on that branch. Use `--force-with-lease` only on the task branch after a rebase. You can open or update the PR and reply to reviews.

Never merge, enable auto-merge, enter a merge queue, push to the default branch, or bypass branch protections. These limits apply to every subagent.

For an existing PR, disable auto-merge and remove it from any merge queue before starting work. Recheck both before each push and report any changes you make. If you can't prevent an automatic merge, stop and report the blocker.

## Workflow

### 1. Implement and verify

Trace the affected code, delegating investigation as needed. Use `architecture` for decisions about data models, APIs, module boundaries, or state ownership. Before editing, create or reuse a dedicated branch and worktree for this task.

Delegate the smallest change that meets the user's goal and have each implementer verify the behavior. Inspect the combined diff and the evidence from each implementer. Discard ineffective changes and never relax the verification criteria to declare success.

### 2. Review

Run `review-loop` on the combined diff. Verify the delegated fixes before deciding whether to start another round. Proceed only on `Clean`. On `Escalate`, report the unresolved concern and stop.

### 3. Open and babysit

Rebase onto the latest target branch before publishing. Recheck any behavior affected by the rebase or conflict resolution.

Use `pull-request` to open or update the PR and babysit it through CI and review.

### 4. Handoff

If the PR has already merged or closed, report that outcome and stop. Otherwise, confirm it can't merge automatically.

Confirm that verification and review cover the final diff. Check the PR's latest commit against the merge readiness criteria in `pull-request`.

- **Ready to merge** means the PR meets all readiness criteria.
- **Waiting for required approval** means only human approval remains.
- **Blocked** means you can't reach readiness without help. Explain what you tried and what would unblock the work.

Include the PR link and the SHA of its latest commit. Explain how you verified the change, what came out of the review, which decisions mattered most, and what risks remain.

## When to involve the user

Resolve technical questions from the code or a focused experiment. Ask when ambiguity changes the outcome, a product decision needs the user's judgment, or you can't verify the change or clear a blocker yourself. Include the relevant evidence and your recommendation.

Ask before you go beyond what the user authorized. This includes making changes in production, deleting data, closing a PR, or modifying unrelated branches.
