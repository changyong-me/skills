---
name: pull-request
description: Write and babysit pull requests. Use when drafting or opening a PR or when asked to monitor a PR through CI and review.
---

# Pull request

Check whether the branch already has a PR. If asked to [babysit the PR](references/babysit.md), start now for an existing PR or as soon as the new one opens. If GitHub's GraphQL rate limit blocks creation or monitoring, use the REST API.

## Write the title and body

Review the local diff against the base branch to confirm it matches the user's goal. Follow the conventions in recently merged PRs and Git history.

Write a short title that explains why the change matters. Use the project's terms. Skip the preamble and write the following three sections in order.

### Summary

Pair a brief explanation with the simplest visual that makes the change clear. Show the whole block when most of it is new, omissions would hide ownership or order, or readers need a copyable example.

- Show logic in pseudocode, execution order in a call tree or interactions and data flow in Mermaid.
- Show UI state and module boundaries in a component tree or file responsibilities in a shallow file tree.
- Use a diff to highlight changes to an existing structure.

### Evidence

Show **Before** and **After**. Prefer paired screenshots for visual changes when available. Otherwise, show test results or command output. If a failing test now passes, include that test in pseudocode.

### Merge danger

Mark **Door** as `two-way` if rollback is cheap or `one-way` if the change is destructive or hard to reverse. Describe the **Blast radius** in one word. Explain the risk if needed.

## Open the PR

Publish only when asked. Check the title, body, quotes and attachments for secrets and private details. Open the PR ready for review so review bots can run. Post follow-up comments only when they serve the user's request.
