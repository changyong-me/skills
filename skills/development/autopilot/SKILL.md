---
name: autopilot
description: Take a change from implementation through independent review to a merge-ready PR.
disable-model-invocation: true
---

# Autopilot

Lead the design, delegate implementation and verify the result yourself. Follow each PR until it's ready for the user to merge. Never merge it yourself.

## Plan the work

Trace the affected code and its callers. Use `codebase-design` to choose the data structures, interfaces and state ownership before assigning work. When adding or revising checks, use `deterministic-checks` to define what should pass and what should fail.

Record these four tasks in the plan and update them at each phase boundary. Keep any item that doesn't apply and explain why.

- **Prerequisites.** Complete any blocking steps before starting parallel work.
- **Independent work.** Identify which files, services or layers can change in parallel.
- **Shared state.** Split shared write targets where possible. Serialize writes only when an invariant requires it.
- **Assignments.** Choose the smallest safe division of work. If one agent should handle it all, say why.

## Delegate implementation

Give closely coupled work, such as one feature or one migration, to a single owner along with the four plan items. Have that owner run independent steps in parallel once prerequisites are met. Delegate in parallel yourself only when the outputs are independent.

Start a fresh subagent for each assignment. Use `delegation` to specify the files in scope, the chosen design and the success criteria. Wait for results without sending a standby reply.

If a subagent can't delegate further, have it implement the change directly. Keep the review independent of the implementer.

## Verify each unit

Keep edits focused. For files derived from an upstream source, check the original before editing. When changing a shared component, update and verify every affected caller.

Build, verify and commit one small unit at a time, including review fixes. Test through the affected interface. Use the project's `verify-<app>` skill when it covers that path. If the result is inconclusive or you tested a different interface, report the gap and leave the unit unverified.

## Review and open PRs

Group commits into PRs so each PR delivers one change with its own evidence. Branch independent PRs from trunk. Stack a follow-up only on the PR that provides the change it needs. Review and publish in dependency order.

Run a separate `review-loop` for each planned PR against its base branch. Run these loops in parallel for independent PRs. If the review ends without approval, stop and bring the unresolved issues to the user.

After approval, use `pull-request` to push the branch, open the PR and monitor it. Share the links and say which PRs are ready and which need the user's attention.

Report what you built, the four plan items and any open decisions. Explain what you chose and why. If you considered multiple designs, compare them in a table.
