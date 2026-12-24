---
name: audit-maintainability
description: Find and prioritize improvements to codebase design, automated checks and documentation. Use when the user says 'audit maintainability'.
---

# Audit maintainability

Find avoidable work and preventable mistakes. Keep the audit read-only. Unless the user specifies a scope, review the working tree, including relevant untracked files.

## Investigate

Run three independent subagents in parallel, one each for [codebase design](references/codebase-design.md), [automated checks](references/automated-checks.md) and [documentation](references/documentation.md). Use fresh contexts and prohibit further delegation.

Use `tech-writing` to brief reviewers on the repository path and scope. Omit hypotheses and other reviewers' conclusions.

For session audits, share the full available transcript as evidence only. Trace corrections, retries, costly tool calls, missing context and skipped checks yourself. Limit repository review to relevant code, checks and documentation.

Ask reviewers what developers and agents must remember, repeat or keep in sync even when everything works. Require evidence of cause and cost, proposed changes and the work or risk each would reduce.

Reviewers flag serious defects even without a pattern or proposed fix. Each reports coverage and blockers even without findings.

## Evaluate

Check coverage against each guide. Return incomplete work to the same reviewer until complete or blocked.

Verify findings against current behavior and group them by root cause. Compare reviewers' proposals with alternatives and the cost of doing nothing.

Consider deletion or simplification first, then the options below in order. Choose the first that addresses the cause at reasonable cost while preserving required behavior, safeguards and knowledge.

1. Use `architecture` to assess simpler designs. Could types or interfaces enforce rules currently left to checks or instructions?
2. For remaining rules, consider lint or CI checks that suggest a fix, or tests that catch the failure.
3. Use `tech-writing` for decisions requiring context or judgment.

Identify checks and instructions each change would make redundant. Keep operational and safety guidance until its replacement works.

## Report

Rank worthwhile changes and explain the top priority. Cite evidence and expected savings or risk reduction for each. Maintenance savings alone can justify a change. Explain departures from recorded decisions.

Report verified serious defects, coverage and gaps even without recommendations.
