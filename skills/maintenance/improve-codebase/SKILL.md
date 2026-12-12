---
name: improve-codebase
description: Prevent recurring mistakes and clean up comments and agent instructions across the repo.
disable-model-invocation: true
---

# Improve codebase

An agent working in one file will often copy the nearest example. Make that example safe to follow, and make it hard to get the change wrong elsewhere in the repo.

## 1. Investigate

Use `tech-writing` for task briefs. Start three read-only reviewers in parallel. Give each one the repository path, scope, and only the linked section of its reference. Cover the whole repo unless the user narrows the scope.

- [Structure](references/structure.md#find-the-pattern) looks for mistakes that keep coming back and the code that makes them easy to repeat.
- [Comments](references/comments.md#check-the-claim) checks which comments and suppressions can go and which point to a problem in the code.
- [Agent docs](references/agent-docs.md#review-each-claim) checks which instructions duplicate the code, which the repo can enforce, and which require judgment.

Ask each reviewer to identify the affected files and symbols, show the evidence for each finding, and suggest the smallest fix. Have them say what they couldn't check. You handle the edits and verification after all three report back.

## 2. Decide what to fix

You have the final say. Check each finding against the current code and its callers. Reject claims the evidence doesn't support. Group findings by root cause and start with the most frequent mistakes.

If the user only asked for an audit, report the findings and stop here.

## 3. Fix and verify

Use `architecture` to decide whether a change to the data model, API, or ownership of state can [prevent a repeat](references/structure.md#prevent-a-repeat). Otherwise try types, then a lint rule or CI check, then a behavioral test. Reserve written instructions for decisions that still need judgment.

Check proposed comment deletions against the [five exceptions](references/comments.md#check-the-claim). Decide which constraints to enforce and [fix the underlying problems](references/comments.md#fix-the-cause). [Revise the agent instructions](references/agent-docs.md#revise-the-instructions) to keep task-specific guidance out of always-loaded files.

Verify that each fix preserves existing behavior. For every new check, confirm it fails on a real past mistake and passes on the fix. Use the same command locally and in CI. When committing, make one commit per root cause.

## 4. Report

Explain what kept going wrong, how you know, and how the change prevents it. If a simpler structural fix wouldn't work, explain why. Include the verification results, any constraints that remain unenforced, and anything you couldn't resolve.
