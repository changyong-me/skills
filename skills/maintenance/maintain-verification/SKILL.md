---
name: maintain-verification
description: Check every mapped feature against source code and the running app, then repair the verification skill.
disable-model-invocation: true
---

# Maintain a verification skill

Find the project skill with launch instructions, user actions and a feature map. If several match and the target is unclear, ask which to use. If none exists, stop and recommend `create-verification`.

Edit only the verification skill's directory. Keep run notes in a temporary location. Report product regressions separately and preserve the expected behavior in the map.

## Reconcile the map with the source

Compare `features/README.md` with the adjacent feature files. Repair missing, duplicate and stale entries and broken links.

Run one read-only subagent per feature file in parallel. Have each trace the feature in source without running the app or editing files. Request a summary, source entry points, any discrepancies with citations and one way to exercise the feature.

Once every file has a summary, spot-check the discrepancies. Inspect recent changes for missing user-facing features. Trace each to a concrete source entry point before adding it. Group the resulting checks by the app state they need.

## Exercise every feature

Drive the app yourself using the skill's launch instructions. Exercise every feature at least once, even when the source matches the map. Run checks serially on a persistent server or UI. Give each short-lived CLI attempt its own isolated session.

Run Doctor before first use, on each fresh session and after a failed action. Continue only when Doctor passes. If the interface is stuck despite a healthy process, reset it or relaunch.

If Doctor fails because its instructions or checks are stale, repair them, restart only the affected components and retry Doctor once. If the retry fails, stop testing, clean up and report **Blocked**.

Capture the action and result as the skill specifies. If a feature is unreachable, record the route attempted and the exact missing prerequisite. Add any missing prerequisite to the map. Count only paths you exercised.

## Verify corrections

- If the instructions misdescribe a working feature, use `documentation` to correct the steps and follow them again.
- If the app works but the controls fail, repair the helper and repeat the action live. Make each helper executable and show its invocation in the skill.
- If the product is broken, record the failure and leave product code unchanged.

Clean up after failed or stalled attempts and after the final retest. Stop only instances you started. On a shared instance, remove only this run's changes. After each cleanup, verify that the evidence still exists at the documented paths.

## Report the outcome

Summarize source and live coverage, unreachable paths, product failures and corrections. Choose one outcome.

- **Clean** means every feature was checked in source and in the app, and the skill needs no corrections. Skip branch creation.
- **Changed** requires the same coverage and proven corrections. Reread every changed file and open one pull request containing only the verification skill changes. Include its link.
- **Blocked** means coverage is incomplete or the corrections cannot be published safely. Explain the blocker and leave the pull request unopened.
