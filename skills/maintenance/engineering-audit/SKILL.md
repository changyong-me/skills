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

List the files to check for comments, suppressions and documentation. Ask reviewers to report what they inspected and skipped, even without findings.

Have each reviewer look for complexity that current requirements don't justify. Request evidence and impact for each problem. Reserve recommendations for yourself.

For session audits, share the full available transcript as evidence only. Read it yourself for issues beyond individual assignments. Trace corrections, retries, costly tool calls, missing information and skipped checks.

Run three read-only subagents in parallel with fresh contexts. Each handles large assignments in batches without further delegation.

## Evaluate

Compare the three reports with the file list. Verify findings against current behavior and group them by root cause.

Prefer deletion or simplification when it solves the problem without losing required behavior, safeguards or knowledge. Otherwise, choose the first option that addresses the cause.

1. Use `architecture` to assess whether design can prevent the mistake or types can rule out invalid states.
2. Consider a lint or CI check that names the fix, or a test that catches the failure.
3. Use `tech-writing` for judgment calls. Keep operational and safety guidance until its replacement works.

## Report

Recommend only changes worth their cost. If a proposal conflicts with a recorded decision, explain what warrants reopening it.

Rank recommendations by impact and likelihood of recurrence. Explain the top priority. Give evidence and expected benefits for each recommendation.

Report coverage gaps. If nothing warrants a change, say so and summarize what you checked.
