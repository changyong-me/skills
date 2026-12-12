# Review

Review only. Leave all files untouched.

Does the change do what the user asked for without breaking callers? Read the scoped diff, untracked files in scope, and surrounding callers and callees. Look for missing requirements, unintended behavior, and failures a real caller can trigger. Skip style issues unless they hide a bug.

## Severity

Use the first matching level.

- **critical** blocks a required workflow, breaks an existing caller's contract, or introduces a security, permissions, data loss, or concurrency hazard.
- **major** causes incorrect behavior in normal use within scope.
- **minor** covers remaining issues, including rare edge cases, small performance costs, and extra compatibility.

## Reporting

Give each finding a stable ID (`R1`, `R2`, ...), severity, and location (`file:line`). Show how to reach the failure, what breaks, and the smallest fix. If you find no issues, say so.

From round two onward, check only open findings and changed code. Mark each open ID resolved or explain why it's still open. Reopen a rejected finding under its original ID only if new evidence contradicts the rejection.
