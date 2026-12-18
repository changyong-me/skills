# Writing a pull request

Use `tech-writing` and project vocabulary. Title the PR by outcome, matching recently merged PRs.

The repository's PR template takes precedence over the guidance below.

## Summary

Lead with the problem and solution. Leave file details to the diff. Place the smallest useful visual next to the point it explains.

- Pseudocode for logic or state.
- Call tree for runtime behavior.
- Component tree for UI structure.
- Shallow directory tree only for repo layout changes.
- Mermaid for system interactions.
- Diff sketch for changes within existing structure.
- Full code block when most of it is new, omissions would hide ownership or execution order, or readers need a copyable example.

## Evidence

Compare the same case before and after. Pair screenshots for visual changes. For behavior, show test results or command output. If a test failed before and passed after, include its pseudocode. Identify any unverified side.

## Merge danger

Call a change a one-way door if it's hard or impossible to reverse and a two-way door if rollback is cheap. Explain what a revert undoes and what persists.

Summarize the blast radius in one word, then identify which users or systems could be affected and how.
