# Recurring mistakes

## Find the pattern

Read recent commits, reverts, review comments, agent instructions, and comments explaining workarounds. Group mistakes by what allowed them to happen. Count a mistake as recurring once you can point to two separate occurrences.

Trace each pattern back to the current code. Look for competing owners of the same state, lists kept in sync by hand, and obsolete paths someone might copy. Show how the mistake can still happen. Check whether an existing type, lint rule, or test should already catch it and why it didn't.

Look for tests that pass when the behavior breaks or fail when only the implementation changes. Name the regression each test misses or the implementation detail it depends on.

## Prevent a repeat

Give each piece of state one owner and each task one supported way to do it. Hide internal APIs so the wrong import fails. Replace lists that have to change together with a single source of truth. Check callers before removing obsolete paths and dead examples.

Use types to rule out invalid states. If the mistake still compiles, add a lint rule or CI check whose error names the file, type, or function to use instead. When a violation is widespread, block new occurrences without forcing a repo-wide rewrite. Require human approval for each exception and record its reason and expiry date on the offending line.

Fix tests that depend on implementation details or miss the regression they cover. Remove them if they serve no purpose.

Verify that each new check fails on a real past mistake and passes on the fix.
