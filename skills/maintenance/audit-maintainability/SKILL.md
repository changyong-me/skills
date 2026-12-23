---
name: audit-maintainability
description: Find and prioritize improvements to codebase design, automated checks and documentation. Use when the user says 'audit maintainability'.
---

# Audit maintainability

Find ways to make the codebase easier to understand, change and verify. Look for work developers and agents could avoid and mistakes the design could prevent.

Keep the audit read-only. By default, audit the working tree, including relevant untracked files. For session audits, limit repository review to the code, checks and documentation relevant to the transcript. Follow any scope the user specifies.

## Investigate

Assign three read-only subagents as reviewers, one per guide. Use `tech-writing` to brief each reviewer on the repository path and scope. Omit hypotheses and other reviewers' conclusions.

- [Codebase design](references/codebase-design.md)
- [Automated checks](references/automated-checks.md)
- [Documentation](references/documentation.md)

Ask reviewers to trace what developers and agents must remember, repeat or keep in sync even when everything works. Request evidence such as coordinated edits, workarounds or retries to show the cause and cost.

Ask reviewers to sketch changes supported by their findings and explain what work or risk each would reduce. Have them flag serious defects, including isolated cases, even without a proposed fix. Report those you verify.

For session audits, share the full available transcript as evidence only. Read it yourself for issues beyond individual assignments. Trace corrections, retries, costly tool calls, missing information and skipped checks.

Run the reviewers in parallel with fresh contexts and no further delegation. Each reviewer reports coverage and blockers even without findings.

## Evaluate

Check coverage against each guide. Return unfinished work to the same reviewer until the review is complete or blocked.

Verify findings against current behavior and group them by root cause. For each cause, compare the reviewers' proposals with other options and the cost of doing nothing.

Consider removal or simplification first, then the options below in order. Recommend the first that addresses the cause at a reasonable cost while preserving required behavior, safeguards and knowledge.

1. Use `architecture` to assess whether a different design could reduce complexity or prevent mistakes. Can types or interfaces guarantee what a check verifies or an instruction asks people to remember?
2. For rules that still need enforcement, consider a lint or CI check that names the fix, or a test that catches the failure.
3. Use `tech-writing` for decisions that require context or judgment.

Identify which instructions or checks the change would make redundant. Keep operational and safety guidance until its replacement works.

## Report

Recommend only changes worth their cost. Maintenance savings alone can justify a change.

Rank recommendations and explain why the first matters most. For each, cite evidence, describe the change and show what work or risk it reduces. Justify any departure from a recorded decision.

Summarize coverage and gaps even when no change is warranted.
