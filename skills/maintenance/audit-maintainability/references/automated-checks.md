# Automated checks

## Identify what each check protects

Look for checks that enforce the same rule. What failure can each catch on its own? Include the cost of keeping test helpers in sync with the behavior they simulate.

When a check rejects an invalid state or call sequence, trace where the code allows it. Identify which inputs come from outside the system and which choices the interface gives callers.

## Trace what runs

Trace lint, type checks and tests from local commands through hooks and CI. Report checks that never run automatically. List any configuration you couldn't inspect separately.

Check which changes trigger each job, which files it covers and whether failures block the change. Look for jobs that silently pass or run only on unrelated changes.

Inspect every lint and type suppression in scope. Read the rule and trace the affected code. Distinguish hidden bugs from style exceptions and false positives. Check whether the diagnostic points to a supported alternative.

## Check what tests catch

Identify tests that pass when behavior breaks or fail when only internals change. Check what they observe, including side effects. Tests of individual helpers can miss errors in how callers combine them.

For each missed regression, show which change the checks accept and why. Prefer a past failure. Name the observable result that distinguishes the failure from the fix.
