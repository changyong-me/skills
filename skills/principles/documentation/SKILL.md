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

## Write instructions for agents

Remove instructions that restate code or types. When a rule can be enforced mechanically, encode it in an API, a type, a lint rule or a test. Keep operational, security and policy safeguards in place until you verify enforcement. Once the check catches a real violation, delete the instruction it replaces.

Keep only the guidance that still requires judgment. Put shared instructions in the main document. Link to specialized guidance where the agent chooses a path. Name the condition and the destination together.

Keep each rule beside its exceptions. Put conditions and warnings before the actions they govern. Number steps only when order matters.

Make it possible to check when each step is complete. Name the full scope, as in "Record the old and new response shapes for every changed endpoint."

When writing a skill, follow the [skill guide](references/skills.md) to choose how agents find it and when to split it.

## Review code comments

Read the surrounding code. If the reason for a comment is unclear, trace the symbol or dependency it names. Keep a comment only when you can confirm one of these reasons.

- It carries a legal or license notice.
- It defines a public API contract.
- It explains behavior imposed by an external dependency, platform or protocol.
- It links to an issue or proposal that explains a constraint the code cannot express.
- It controls formatting or suppresses a lint rule you verified is faulty, pedantic or limited to style.

Delete the comment if no reason holds after investigation. If the comment compensates for confusing code, identify the symbol that needs a clearer name, type or design.
