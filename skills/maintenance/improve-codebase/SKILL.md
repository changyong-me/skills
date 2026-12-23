---
name: improve-codebase
description: Prevent recurring mistakes and clean up agent instructions across the repo. Use when the user says 'improve codebase'.
---

# Improve codebase

## Investigate

Use `tech-writing` to brief two parallel read-only reviewers. Give each the repo path, scope (defaulting to the whole repo) and only its linked section.

- [Find recurring mistakes](references/recurring-mistakes.md#find-the-pattern).
- [Review agent instructions](references/agent-docs.md#review-each-claim).

Request files, symbols, evidence, minimal fixes and coverage gaps. After both report, verify findings against current code and callers. Group supported findings by root cause. For audits, report and stop.

## Fix and verify

Handle edits and verification yourself, most common causes first. Use `architecture` to [prevent recurrence](references/recurring-mistakes.md#prevent-a-repeat) through data models, APIs, module boundaries or state ownership. Otherwise try types, lint or CI, then behavioral tests. [Revise agent instructions](references/agent-docs.md#revise-the-instructions) to keep only judgment calls.

Verify existing behavior with the same command locally and in CI. Use the project's `verify-<app>` skill when it covers the affected behavior. If committing, use one commit per cause.

Report causes, evidence, prevention and why simpler fixes fell short. Include deleted instructions, automated checks, remaining judgment calls, verification results and unresolved or unchecked risks.
