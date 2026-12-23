---
name: create-verification
description: Create a project skill that verifies the app through real user actions. Use when the user says 'create verification'.
---

# Create a verification skill

Write `verify-<app>` so a new agent can launch, exercise and verify the app without session context.

## Run the app

Read the quickstart, build scripts and tests before asking about gaps. Choose the primary interface and note alternatives. Reuse existing controls and capture methods such as browser selectors, pseudoterminal scripts or public HTTP endpoints.

Run the project's startup command. Identify ports, environment variables, credentials and seed data. Test whether separate ports, profiles and data directories isolate concurrent runs. Otherwise instruct agents to stop if the instance is in use.

Document any temporary substitute for an unrelated missing file or directory and remove it during cleanup. Resolve other startup or build failures before writing. If blocked, stop and report the failure.

## Write the skill

Use `tech-writing` and the project's local skill convention. In `verify-<app>/`, write `SKILL.md` and `agents/openai.yaml`. Match `name` to the directory. Identify the app, interface and use case in `description`.

Fill these sections with commands and observations from this checkout.

- **Launch** starts from empty data, runs migrations and seeding, and checks readiness beyond connectivity. Build short-lived CLIs once and isolate each attempt.
- **Doctor** provides one read-only check for the expected build and instance. Run it before first use and whenever trouble arises. Include port ownership and authentication where relevant.
- **Drive** follows the feature map through the real interface. Use accessible names, stable attributes, prompts or routes. Avoid internal setters and test endpoints. Mock only existing external boundaries.
- **Evidence** specifies capture methods and paths for actions, results and actual side effects. Inspect files, traffic or Git refs to confirm what dry runs skip.
- **Cleanup** tracks and stops only instances this run started, never by process name. Remove scratch data and store evidence elsewhere.
- **Helpers** shows how to run each supplied script. Make them executable.

## Map and test

Select three to five main features from routes, commands, menus or docs. Follow the [map format](references/feature-map.md) for `features/README.md` and each feature file. Link the index from Drive. Record missing seed prerequisites and failures in Gotchas without changing the journey.

Follow the generated instructions yourself. Launch, run Doctor, exercise one mapped feature and capture evidence. Clean up after every attempt, including failures, and confirm the evidence survived at the documented path. Fix gaps and repeat until successful.

If blocked, mark the skill as a draft and explain why. List setup steps a substitute environment left unverified. Report the feature tested and evidence path. Recommend `maintain-verification` for upkeep. Suggest schedules only on request.
