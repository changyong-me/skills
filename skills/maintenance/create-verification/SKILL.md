---
name: create-verification
description: Create and test a project skill that verifies an app through real user actions.
disable-model-invocation: true
---

# Create a verification skill

Write `verify-<app>` so an agent new to the project can launch the app, exercise a feature and show what happened.

## Run the app

Read the quickstart, build scripts and tests. Identify the main user interface and any alternatives. Look for existing ways to control the app and capture results. Ask the user only about gaps the project cannot resolve.

Before launch, check the required ports, environment variables, credentials and seed data. Determine whether separate ports, profiles and data directories can isolate this run. If isolation is unavailable and another session owns the instance, stop before startup. Otherwise, run the documented startup command.

If the build or startup fails, resolve the failure or report the blocker before generating instructions. If an unrelated missing asset needs a temporary substitute, document it and remove it during cleanup.

## Write the skill

Use `documentation` to write `verify-<app>/SKILL.md` in the project's local skill directory. In the frontmatter, set `name` to the directory name. In `description`, name the app, its interface and when to use the skill.

Write these sections with commands and observations from the running project.

- **Launch** explains how to isolate the run or check that the instance is free before starting. Give the commands to start with empty data, run migrations and seed the app. Name a readiness signal that proves the app is usable. For a short-lived CLI, build once and run each attempt in an isolated session.
- **Doctor** gives one read-only check for the expected instance and build. Check port ownership and authentication where relevant. Run it before the first action and whenever the app behaves unexpectedly.
- **Drive** follows the real user path through the feature map. Use stable controls such as accessible names, prompts or routes. Avoid internal setters and test-only endpoints. Mock only external services behind existing production boundaries.
- **Evidence** names the capture commands and output paths. Record the action, its visible result and any side effects. For dry runs, inspect the relevant files, network traffic or remote state to establish what the command actually skipped.
- **Cleanup** stops only instances this run started and removes its scratch data. Identify processes by the handles captured at launch. Store evidence outside the cleanup paths.
- **Helpers** shows how to invoke each supplied script. Make every helper executable.

## Map the first features

Identify the main features from routes, menus, commands or docs. Aim for three to five to start. Follow the [feature map guide](references/feature-map.md) to write `features/README.md` and one file per feature. Link the index from Drive.

## Test the generated instructions

Follow the written steps from Launch through Doctor. Exercise one mapped feature and capture evidence. Run Cleanup after every attempt, including failures. Confirm that every instance you started has stopped and that the evidence remains at the documented path.

Fix gaps and repeat until the instructions work. If blocked, mark the skill as a draft and report where verification stopped. If you used a substitute environment, list the setup steps that remain unverified on the target.

Report the feature tested and the evidence location. Point the user to `maintain-verification` for upkeep. Suggest a schedule only on request.
