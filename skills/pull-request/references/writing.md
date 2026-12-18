# Writing a pull request

Use `tech-writing` and project vocabulary. Match recent merged titles and name the outcome, e.g. “Keep unsent replies when switching threads”.

If the repository has a PR template, follow it and apply the guidance below where it fits.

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

Compare the same case before and after the change. Pair screenshots for visual changes. For behavior, show test results or command output. If a regression test failed before and passed after, show the test in pseudocode. State which side you couldn't verify, if any.

## Merge danger

Call a change a one-way door if it's hard or impossible to reverse and a two-way door if rollback is cheap. Explain what a revert undoes and what persists.

Summarize the blast radius in one word, then identify which users or systems could be affected and how.
