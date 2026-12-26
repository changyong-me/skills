---
name: delegation
description: Write a self-contained brief for another agent. Use when turning agreed work into an issue or assigning a task to a subagent.
---

# Delegation

Use `documentation` to write the brief. In a few plain sentences, state the goal, how to verify it and what counts as a pass. Specify the evidence to return, such as command output, a saved value or a before-and-after measurement.

Share relevant symptoms, reproduction steps, logs or links. Leave out suspected causes until the agent describes the problem in its own words.

State the constraints and leave implementation choices to the agent. Omit lists of skills and steps the workflow already provides. Name a skill only to override a default choice.

## Write an issue

Summarize the change in the title. Describe the current and desired behavior, including relevant edge cases and errors. Give each acceptance criterion its own checkbox and make it independently verifiable. State what's out of scope.

Name stable interfaces such as commands, types or function signatures. Omit file paths and line numbers because they can change before anyone picks up the issue.

## Brief a subagent

Define the agent's assignment and the artifact or report it should return. If agents write in parallel, give each its own writable output.

For large files or long command outputs, ask the agent to summarize its findings and cite the supporting evidence. For verification tasks, ask for every defect the agent can demonstrate.
