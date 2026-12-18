# Recurring mistakes

## Find the pattern

Search recent commits, reverts, reviews, agent instructions and workaround comments for two or more incidents with the same cause.

Show how each mistake remains possible today and why existing types, lint or tests missed it. Look for competing state owners, hand-synced lists and obsolete examples. Identify tests by the regression they miss or the implementation detail they depend on.

## Prevent a repeat

Give state one owner, expose one supported path per task and hide internal APIs so wrong imports fail. Derive parallel lists from one source. Check callers before deleting obsolete paths or examples.

Rule out invalid states with types. If the mistake still compiles, make lint or CI errors name the correct file, type or function. For widespread violations, block new ones first. Require human approval per exception and record the reason and expiry on the offending line.

Repair brittle or ineffective tests and delete useless ones. Prove each new check fails on a past mistake and passes on the fix.
