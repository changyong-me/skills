---
name: create-verification
description: Create a project skill that verifies the app through real user actions.
disable-model-invocation: true
---

# Create a verification skill

Write a `verify-<app>` skill for an agent opening this repo for the first time. It should be able to start the app, use a feature, and show what happened without relying on anything in this conversation.

## 1. Run the app

Find out how people use the app. If it has several interfaces, pick the main one and note the others. Read the quickstart, build scripts, and existing tests before asking the user for anything you can't discover from the repo.

Try the project's own startup command. Check which ports, environment variables, credentials, and seed data it needs. Find out whether two copies can run with separate ports, profiles, and data directories. If they can't, tell the next agent to stop if someone else is using the instance.

Look for an existing way to control the app and capture the result. A browser test may already have the selectors you need. A terminal app might have a script that drives a pseudoterminal. For a service, try the public HTTP endpoints.

If an unrelated missing file or directory blocks startup, the skill can create a temporary substitute. Identify it in the instructions and remove it during cleanup. Resolve any other build or startup failures before writing the skill. If you can't, stop and report exactly what failed.

## 2. Write the skill

Use `tech-writing` and follow the project's convention for local skills. In `verify-<app>/`, write `SKILL.md` and `agents/openai.yaml`. Use the directory name as the frontmatter `name`. In `description`, name the app and interface and explain when to use the skill.

Use these sections in the generated skill. Fill them with commands and observations from this checkout.

- **Launch** gives the exact steps to reach a usable app from an empty data directory, including migrations and seed data. Show how to tell it's ready. A database can accept connections while its setup scripts are still running. For a short-lived CLI, build once and start each attempt in a fresh, isolated session.
- **Doctor** gives one read-only check that confirms you're using the expected build and instance. Check port ownership and authentication where relevant. Run it before the first interaction and whenever something looks wrong.
- **Drive** explains how to follow the feature map through the real interface. Use accessible names, stable attributes, prompts, or routes in place of screen coordinates or tab order.
- **Evidence** says what to capture and where to save it. Record the action and resulting state, including side effects such as a file written or a row inserted. A screenshot of a success message alone can't prove the data was saved.
- **Cleanup** stops only the processes this run started and removes its scratch data. Track instances individually. Never stop processes by name. Save evidence outside the directories cleanup removes.
- **Helpers** shows how to run each script the skill supplies. Make each script executable.

Exercise the same path a user takes. Internal setters and test-only endpoints can bypass the behavior you're trying to verify. Use mocks only at an existing boundary to an external system. For a dry run, inspect files, network activity, or Git refs to see which side effects it actually skips.

## 3. Map the features

Start with three to five of the main features you found in routes, commands, menus, or docs. Follow the [feature map guide](references/feature-map.md) to write `features/README.md` and one file per feature. Link the index from the generated skill's Drive section.

If a journey fails because the seed data lacks a prerequisite, record the failure and explain it in the feature's Gotchas section. Keep the original journey intact.

## 4. Try the skill yourself

Follow the generated instructions from start to finish. Launch the app, run the health check, exercise one mapped feature, and capture the evidence. Run cleanup after every attempt, including failed ones. Confirm the evidence still exists where the skill says it should.

Fix any gaps and repeat until the instructions work. If you can't complete a run, mark the skill as a draft and explain what blocked you. If you used a substitute environment, list the setup steps it handled for you that still need verification on the target.

Tell the user which feature you verified and where to find the evidence. Point them to `maintain-verification` for keeping the map up to date. Suggest a schedule only if they ask.
