---
name: pull-request
description: Write and babysit pull requests. Use when drafting a PR, opening one or monitoring a PR or stack until it's ready to merge.
---

# Pull request

Write the PR so a reviewer can understand the change, see it work and judge the risk in a minute. If the task includes monitoring, [babysit the PR or stack](references/babysit.md) until it's ready to merge.

## Open the PR

If the change depends on another PR, use that PR's branch as the base. Check the diff against the base branch for unrelated changes. Keep them out of the PR and rebase the work into small commits that can land in order.

[Write the title and body](#write-the-title-and-body) from the final diff. When asked to publish, push the branch and open the PR ready for review with `gh pr create --base <base-branch>` without `--draft`.

After opening a dependent PR, run `gh stack link --base <trunk> <pr-number>...` with all open PR numbers in the chain, from bottom to top. Verify the order on GitHub. If stacking is unavailable, keep the parent branches as bases and report that no stack was created.

## Write the title and body

Use `type(scope): subject` for the title. Name the relevant function, type or component when it identifies the change. Skip the preamble and keep the following three sections under 40 lines in total.

### Summary

Choose the smallest view that explains the change. Use several views if needed and put each beside the text it supports. Show the whole block when most of it is new, when omissions hide ownership or order, or when reviewers need a copyable example.

- Show logic in pseudocode, execution order in a call tree or interactions and data flow in Mermaid.
- Show UI state and module boundaries in a component tree or file responsibilities in a shallow file tree.
- Use a diff when the surrounding structure stays the same.

### Evidence

Show **Before** and **After**. Prefer paired screenshots for visual changes when you can capture them. Command output and test results also provide strong evidence. If a failing test now passes, show that test in pseudocode.

### Merge danger

Mark **Door** as `two-way` if rollback is cheap or `one-way` if the change is destructive or hard to reverse. Consider the full impact on users and consumers, then describe the **Blast radius** in one word. Optionally explain the rollback or potential consequences.
