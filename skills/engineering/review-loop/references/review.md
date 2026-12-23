# Review

Read only. Check the scoped diff, relevant untracked files, callers and callees for missed requirements, unintended behavior and reachable failures. Flag style only when it hides bugs.

On follow-up, check open findings, changed code and any unfinished scope from the brief. Resolve each open ID or explain why it remains. Reopen rejected IDs only with contradictory new evidence.

## Severity

Rare edges, other execution paths and test requests without a specific regression are always `minor`. Otherwise use the first match.

- **critical** if the change misses its goal.
- **major** if a real caller will hit a bug.
- **minor** otherwise.

## Report

Give each finding a stable ID (`R1`, `R2`, ...), severity, `file:line`, trigger, failure and smallest fix. If none, say so.

If you couldn't finish, mark the review incomplete and list what remains unchecked, even if you found no issues.
