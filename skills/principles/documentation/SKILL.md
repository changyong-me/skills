---
name: documentation
description: Write for people and agents without session context. Use when writing or reviewing repository docs, comments, agent instructions, skills, commit messages or pull request descriptions.
---

# Documentation

Start with the task the reader needs to finish or the decision they need to make. Explain what they cannot learn from the code, such as why a constraint exists or when an exception applies.

Give each fact one home. Link to the schema, configuration file or command help when readers can find the answer there.

## Choose the document type

Choose one purpose per document. Link to other documents when readers need a different kind of help.

- In a tutorial, name what the reader will build and show the expected result of each step.
- In a how-to guide, lead with the common path. Introduce alternatives where the reader must choose.
- In a reference, organize entries in the same order as the interface they describe.
- In an explanation, describe the constraints, alternatives and tradeoffs behind a decision.

Use the project's terms and the exact names of commands, flags and symbols. Replace generic claims with observable effects. Cut sentences that change neither understanding nor action.

## Prune agent instructions

Remove instructions that restate code or types. Cut redundant steps and unnecessary templates. Delete reference files that add no information.

Enforce rules through APIs, types, lint rules or tests whenever possible. Keep operational, security and policy safeguards in place until you verify enforcement. Once the check catches a real violation, delete the instruction it replaces.

Keep written guidance only for decisions that require judgment. If you need to repeat that guidance or correct the same mistake again, make the instruction more prominent and show an example of the mistake.

## Write agent instructions

Keep shared instructions and required steps in the main document. Link to specialized guidance where the agent chooses a path. Name the condition and the destination together.

Keep each rule beside its exceptions. Put conditions and warnings before the actions they govern. Number steps only when order matters.

Make it possible to check when each step is complete. Name the full scope, as in "Record the old and new response shapes for every changed endpoint."

## Design agent skills

Use explicit invocation when the user decides whether to start the task. Write a short description for someone choosing a skill.

Allow automatic invocation when an agent should recognize the task on its own or another skill needs the guidance. Name each distinct situation in the description once. Use the terms people already use for the task.

Move details needed by one branch into a linked reference. Give that branch its own skill when it has an independent trigger or several skills need to invoke it.

If agents miss a reference, make its trigger more precise before moving the content inline. If they skip a step, make its completion condition observable. Try the same task with and without a disputed instruction and keep it only if it improves the result.

## Review code comments

Read the surrounding code. If the reason for a comment is unclear, trace the symbol or dependency it names. Keep a comment only when you can confirm one of these reasons.

- It carries a legal or license notice.
- It defines a public API contract.
- It explains behavior imposed by an external dependency, platform or protocol.
- It links to an issue or proposal that explains a constraint the code cannot express.
- It controls formatting or suppresses a lint rule you verified is faulty, pedantic or limited to style.

Delete the comment if no reason holds after investigation. If the comment compensates for confusing code, identify the symbol that needs a clearer name, type or design.
