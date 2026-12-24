# Writing a pull request

Use `tech-writing` and project vocabulary. Title the PR by outcome, matching recently merged PRs. Follow the repository's template if available. Otherwise, start with Summary and add the remaining sections in order as needed.

## Summary

Lead with the problem and solution. Leave file details to the diff. If a visual helps, place it next to the point it explains.

- Pseudocode for logic or state.
- Call tree for runtime behavior, component tree for UI structure or shallow directory tree for repository layout.
- Mermaid for system interactions.
- Diff sketch for changes to existing code.
- Full code block for mostly new code, copyable examples or cases where omissions hide ownership or execution order.

## Evidence

Compare the same case before and after when possible. Pair screenshots for visual changes. For behavior changes, show test results or command output. If a test failed before the fix and passed afterward, include its pseudocode. Note verification gaps.

## Merge danger

For risky or hard-to-reverse changes, describe who or what could be affected and how. Explain what a revert undoes and what persists.
