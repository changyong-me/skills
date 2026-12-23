---
name: maintain-verification
description: Check a project's verification skill against the running app and update its feature map and scripts. Use when the user says 'maintain verification'.
---

# Maintain a verification skill

Edit only the verification skill's directory. Keep working notes outside the repo. Report product regressions without changing expected behavior.

## Find the map

Find the project skill with launch and control instructions and a feature index. Ask if several match and the target is unclear. If none exists, recommend `create-verification` and stop.

Reconcile `features/README.md` with adjacent files. Fix missing, duplicate or stale entries and broken links.

## Check the source

Use `tech-writing` to brief parallel reviewers, one per feature file. Have each trace user actions without edits or app runs. Request source entry points, short reproduction steps and discrepancies.

After all report, spot-check discrepancies. Search recent changes for unmapped features and trace their entry points before adding them. Group checks by shared app state.

## Try every feature

Follow Launch and exercise every feature yourself, even when the source matches. Run checks serially on persistent servers or UIs. Isolate each short-lived CLI attempt.

Run the read-only health check before first use, on every fresh session and after failures. Fix stale checks and retry once, restarting only affected components. Reset or relaunch a stuck interface even if the process looks healthy.

Capture actions and results as instructed. For unreachable features, record the attempted path and missing prerequisite. Add missing prerequisites to the map. Count only exercised paths.

Clean up failed attempts even after hangs or crashes. On shared instances remove only this attempt's changes. Check evidence at its documented path after every cleanup.

## Correct and report

Use `tech-writing` to fix instructions and add missing journeys. If the app works but the skill fails, repair steps or scripts and retry. Make helpers executable and document usage in the skill body.

After the last check, even if blocked, stop instances you started and remove temporary state. Report covered and unreachable paths, product issues and one outcome.

- **Clean** requires full source and app coverage with no corrections. Skip branch creation.
- **Changed** requires the same coverage and verified corrections. Only then reread changed files and use `pull-request` to open one skill-only PR. Include its link.
- **Blocked** means coverage or safe publication failed. Explain why.
