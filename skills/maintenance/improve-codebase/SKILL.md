---
name: improve-codebase
description: Prevent recurring mistakes and clean up agent instructions across the repo.
disable-model-invocation: true
---

# Improve codebase

An agent working in one file will often copy the nearest example. Make that example safe to follow, and make it hard to get the change wrong elsewhere in the repo.

## 1. Investigate

Use `tech-writing` for task briefs. Start two read-only reviewers in parallel. Give each one the repository path, scope, and only the linked section of its reference. Cover the whole repo unless the user narrows the scope.

- [Recurring mistakes](references/recurring-mistakes.md#find-the-pattern) identifies the code that makes past mistakes easy to repeat.
- [Agent docs](references/agent-docs.md#review-each-claim) lists every file agents use for guidance and classifies each instruction.

Ask each reviewer to identify the affected files and symbols, show the evidence for each finding, and suggest the smallest fix. Have them say what they couldn't check. You handle the edits and verification after both report back.

## 2. Decide what to fix

Check each finding against the current code and its callers. Reject claims the evidence doesn't support. Group findings by root cause.

If the user only asked for an audit, report the findings and stop here.

## 3. Fix and verify

Fix the most common structural problems first. Use `architecture` to decide whether a change to the data model, API, or ownership of state can [prevent a repeat](references/recurring-mistakes.md#prevent-a-repeat). Otherwise try types, then a lint rule or CI check, then a behavioral test. Reserve written instructions for decisions that still need judgment.

[Revise the agent instructions](references/agent-docs.md#revise-the-instructions) to remove duplicates and replace enforceable rules with code or checks.

Verify that each fix preserves existing behavior. Use the same command locally and in CI. When committing, make one commit per root cause.

## 4. Report

- Explain what kept going wrong, how you know, and how the change prevents it. If a simpler structural fix wouldn't work, explain why.
- Summarize which instructions you deleted, what the repo now enforces, and what still needs judgment.

Include verification results, unenforced constraints, and anything you couldn't check or resolve.
