# Writing a pull request

Use `tech-writing` and the project's vocabulary. State the outcome in the title, following the style of recently merged PRs.

Use the repository's PR template when available. Otherwise, start with Summary and include the remaining sections in order when they apply.

## Summary

Lead with the problem and solution. Leave file-by-file details to the diff. If a visual helps, place the simplest one next to the point it explains.

- Pseudocode for logic or state.
- Call tree for runtime behavior.
- Component tree for UI structure.
- Shallow directory tree only for repo layout changes.
- Mermaid for system interactions.
- Diff sketch for changes to an existing structure.
- Full code block when most of the code is new, omissions would hide ownership or execution order, or readers need a copyable example.

## Evidence

For changes to behavior or appearance, compare the same case before and after when possible. State what you couldn't verify.

Use paired screenshots for visual changes. For behavior changes, show test results or command output. If a regression test failed before the fix and passed afterward, summarize it in pseudocode.

## Merge danger

Include this section when rollback is difficult or the change puts users, data or other systems at risk. Describe who or what could be affected and how. Explain what a revert undoes and what persists.
