---
name: tech-writing
description: Technical writing for humans and agents. Use when writing or editing repo docs, commit messages, issues, specs, subagent prompts, AGENTS.md/CLAUDE.md, or skills.
---

# Tech writing

Write for humans and agents without session context. Favor readability unless an agent alone executes the instructions.

- For commits, match `git log` conventions. Name the behavior change in the subject. Explain the rationale and observable impact in the body. Leave details to the diff.
- For issues, specs, handoffs, PR follow-ups and subagent prompts, use [task briefs](references/task-briefs.md).
- For agent definitions, `AGENTS.md` and `CLAUDE.md`, use [agent instructions](references/agent-docs.md).
- For skills, including descriptions and references, use [agent instructions](references/agent-docs.md) and [skill mechanics](references/skill-mechanics.md).

## What to keep

Lead with the decision or contract. Describe observable behavior, failure modes, invariants and scope limits. Reserve steps for runnable procedures. Make claims and completion criteria independently checkable.

Record rationale, rejected alternatives, unwritten conventions and pitfalls. Anchor guidance to interfaces and domain concepts that survive refactors. Link to code, config or command help when lookup is cheap. Keep each rule with its exceptions in one place.

Keep common instructions inline. Link to branch-specific detail where readers decide whether they need it. Split long documents by task or phase. Use short paragraphs, headings for lookup and one example where context is missing.

## What to cut

Use plain words, one name per concept and specifics over generalities. State the desired behavior. Pair hard prohibitions with the safe action.

Check each section against its references. Delete clichés, claims that fit any project and whole sentences that change neither understanding nor action.
