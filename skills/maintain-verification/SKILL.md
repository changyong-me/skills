---
name: maintain-verification
description: Check a project's verification skill against the running app and update its feature map and scripts.
disable-model-invocation: true
---

# Maintain a verification skill

Check every mapped feature against the source and try it in the running app. A keyboard shortcut can look right in the code and still do nothing in the app because the browser intercepts it first.

Only edit the verification skill's own directory. If a feature has stopped working, report the regression and leave the expected behavior in the map.

## 1. Find the feature map

Look for a project skill with instructions for launching and controlling the app and an index of user-facing features. If several match and the target is unclear, ask which one to maintain. If none exists, point the user to `create-verification` and stop.

Compare `features/README.md` with the files beside it. Fix missing, duplicate, or stale entries and broken links. Keep working notes outside the repo.

## 2. Check the source

Use `tech-writing` for task briefs. Start one reviewer per feature file in parallel. Each reviewer traces the feature through the source without editing files or running the app.

Ask each reviewer what a user can do and how you could try it in a few steps. Have them cite the entry points in the source and show where the map differs, if at all.

Once you have a summary for every feature file, spot-check the discrepancies reviewers found. Group checks that can share the same app state.

What if a new feature never made it into the map? Look through recent changes for missing features and trace each one to its entry point in the source before adding it.

## 3. Try every feature

Even if the source matches the map, exercise each feature at least once yourself. Follow the skill's Launch instructions. Run checks one at a time on a long-lived server or UI. For a short-lived CLI, use a fresh isolated session for each attempt.

Run the skill's read-only health check before the first interaction, on every fresh session, and after a failed attempt. If the process looks healthy but the interface is stuck, reset it to a known state or relaunch it. If the health check itself is out of date, fix it and retry once. Restart only what the fix invalidated.

Capture the action and its result using the skill's evidence instructions. If you can't reach a feature, record the path you tried and the specific prerequisite you lack, such as an entitlement or a supported OS. Add any missing prerequisite to the map. Only claim coverage for paths you exercised.

Clean up after failed attempts even if the app hangs or exits. On a shared instance, remove only what the attempt left behind. After every cleanup, check that the evidence still exists at the documented location.

## 4. Fix the skill

Use `tech-writing` to correct inaccurate instructions and add missing user paths. If a feature works but the skill can't drive it, fix the steps or scripts and try the feature again. Make each helper executable and show how to run it in the skill body.

Once you've verified the last correction, stop any instances you started and remove temporary state. Run this final cleanup even if you're blocked, and confirm the evidence survived.

## 5. Report the outcome

Summarize what you covered, which paths you couldn't reach, and any product issues you found. Give one outcome for the run.

- **Clean** means you checked every feature in the source and the app and the skill needs no corrections. Don't create a branch.
- **Changed** means you completed the same checks and verified the corrections.
- **Blocked** means you couldn't finish coverage or safely publish the corrections. Explain what prevented you from finishing.

Only open a PR for a changed run. Reread every changed file, then use `pull-request` to open one PR with just the skill changes. Include the link in your report.
