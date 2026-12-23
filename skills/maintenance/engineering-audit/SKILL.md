---
name: engineering-audit
description: Find and prioritize improvements to codebase design, automated checks and documentation. Use when the user says 'engineering audit'.
---

# Engineering audit

Audit the working tree, including relevant untracked files, unless the user specifies a different scope. Keep the audit read-only.

## Investigate

Use `tech-writing` to brief three reviewers, one per guide. Include the repository path and scope. Omit hypotheses and other reviewers' conclusions.

- [Codebase design](references/codebase-design.md)
- [Automated checks](references/automated-checks.md)
- [Documentation](references/documentation.md)

Ask each reviewer to look for defects and unnecessary complexity. Even when behavior is correct, identify avoidable work involved in understanding, changing or verifying it. Request evidence and impact for each problem. Reserve recommendations for yourself.

For session audits, share the full available transcript as evidence only. Read it yourself for issues beyond individual assignments. Trace corrections, retries, costly tool calls, missing information and skipped checks.

Run three read-only subagents in parallel with fresh contexts and no further delegation. Each reviewer lists relevant files, tracks progress across batches and reports coverage and blockers even without findings.

## Evaluate

Check coverage against each guide. Return unfinished work to the same reviewer until the review is complete or blocked.

Verify findings against current behavior and group them by root cause. For each cause, ask which requirement justifies the complexity. What would break or be lost if you removed the feature, option, abstraction, check or instruction?

Prefer removal or simplification when it resolves the cause and preserves required behavior, safeguards and knowledge. Otherwise, choose the first option that addresses the cause.

1. Use `architecture` to assess whether a different design can reduce complexity, prevent mistakes or rule out invalid states.
2. Consider a lint or CI check that names the fix, or a test that catches the failure.
3. Use `tech-writing` for judgment calls. Keep operational and safety guidance until its replacement works.

## Report

Recommend only changes worth their cost. If a proposal conflicts with a recorded decision, explain what warrants reopening it.

Rank recommendations by impact, likelihood of failure and ongoing maintenance cost. Explain why the top priority warrants action now. Give evidence and expected benefits for each recommendation.

Report coverage gaps. If nothing warrants a change, say so and summarize what you checked.
