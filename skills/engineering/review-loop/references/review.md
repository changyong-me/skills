# Review

Review only. Leave all files untouched.

Does the change do what the user asked for without breaking callers? Read the scoped diff, untracked files in scope, and surrounding callers and callees. Look for missing requirements, unintended behavior, and failures a real caller can trigger. Skip style issues unless they hide a bug.

## Severity

Always classify rare edge cases, issues on other execution paths, and test requests that name no specific regression as `minor`. For all other findings, use the first matching level.

- **critical** means the change fails to achieve its stated intent.
- **major** means a real caller will encounter a bug.
- **minor** covers everything else.

## Reporting

Give each finding a stable ID (`R1`, `R2`, ...), severity, and location (`file:line`). Show how to reach the failure, what breaks, and the smallest fix. If you find no issues, say so.

From round two onward, check only open findings and changed code. Mark each open ID resolved or explain why it's still open. Reopen a rejected finding under its original ID only if new evidence contradicts the rejection.
