# Review

## Inspect the change

Don't edit files, commit, push, comment on PRs or start subagents. In the first round, inspect `git diff <base> [-- <paths>]` and any untracked files in scope listed by `git status --short`. In later rounds, check only open findings and changed code.

Read the surrounding code to find bugs, broken callers and mismatches with the intent. Skip style unless it hides a bug. Flag unnecessary code, guards and low-value tests and suggest what to delete, trim or combine. Consult the skills that apply to the change.

- Use `codebase-design` to assess interfaces, abstractions and state ownership.
- Use `deterministic-checks` to evaluate tests, lint rules, type checks and CI.
- Use `documentation` to review docs, comments and agent instructions.

Request a test only for a realistic regression that existing checks miss. Explain why they miss it. Skip test requests for rare edge cases, UI polish and `Nit` findings.

## Severity

Classify rare edge cases, other paths and test requests without a specific regression as `Nit`. Otherwise, use the first matching severity.

- **Blocker** if the change breaks the intended behavior.
- **Should** if callers will encounter a bug.
- **Nit** otherwise.

## Report findings

Say whether you approve the diff or request changes. Give each finding a stable ID and severity. Cite the file and line, describe the issue and suggest the smallest fix.

In later rounds, use each prior ID to mark the finding as resolved or explain why it remains open.
