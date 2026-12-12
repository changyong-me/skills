# Writing a pull request

Use the `tech-writing` skill for the prose.

Check recent merged PRs for the repository's title convention. Name the outcome a reviewer would care about. “Keep unsent replies when switching threads” tells them more than “Refactor the reply editor”.

Follow the repository's PR template when it has one. Otherwise use the three headings below. Write in the project's vocabulary and skip the preamble.

Aim for a description a reviewer can read in under a minute. Link to detailed logs and reports.

## Summary

Lead with the problem and how the change solves it. Leave the file-by-file walkthrough to the diff.

Pick the smallest visual that makes the change clear.

- Show logic or state changes with pseudocode.
- Show runtime behavior with a call tree.
- Show UI structure with a component tree.
- Use a shallow directory tree only when the change is about how the codebase is organized.
- Show interactions between systems with a Mermaid diagram.
- Use a diff sketch when the surrounding structure already exists.

## Evidence

Show the same case before and after the change. For a visual change, use paired screenshots. For a behavior change, show the relevant test result or command output. If you could only verify one side, say which one you observed and what remains unverified.

## Merge danger

Who could be affected if this goes wrong? Explain what a revert would undo and what would survive it. For example, reverting the editor can stop new drafts from being saved while leaving existing drafts on disk.
