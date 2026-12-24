---
name: deterministic-checks
description: Design reproducible checks for specific failures. Use when adding or revising lint rules, type checks, CI checks or tests, diagnosing flaky checks, suppressing diagnostics or adding exceptions to checks.
---

# Deterministic checks

Name the mistake and the evidence that distinguishes it from valid behavior. The same input under the same conditions must always produce the same verdict. Leave decisions that require judgment to a reviewer.

## Choose where to enforce the rule

- If the interface offers a wrong choice, remove that choice.
- If a value can represent an invalid state, rule it out with a type.
- If the compiler accepts a forbidden pattern, catch it with a lint rule or a CI check.
- If the rule depends on what happens when the code runs, test the observable result.

Make the error message name the fix. For example, when rejecting an internal import, name the public module callers should use. If violations are widespread, block new ones while existing callers migrate.

Get human approval before adding any exception to a check. Record the exception on the offending line with its reason and expiry date.

## Test what callers observe

Drive the public interface with a concrete input. Derive the expected result from the requirement. Check the return value, the error callers handle, the state they can read back or the effect on another system.

Pair a claim that something never happens with a case where it must happen. To test receipt delivery, place an order and verify that one receipt arrives. Retry the same order and verify that the total stays at one. A test that checks only for duplicates would pass if no receipt ever arrived.

A useful test fails when the behavior breaks and still passes when only the implementation changes. If the test fails after a refactor, check whether it depends on a private helper or an internal call sequence. Keep the expected behavior intact unless the requirement changes.

## Verify the check

Run the check against a real violation and a valid case. Confirm that it rejects the violation for the intended reason and accepts the valid case.

For a regression, reproduce the failure before changing the code. Rerun the same case after the fix and confirm it passes. Use the same command locally and in CI.

If results vary across runs, isolate timing dependencies and shared state. If a permanent test would require brittle mocks or extensive unrelated setup, use the smallest executable reproduction that demonstrates the failure and the fix.
