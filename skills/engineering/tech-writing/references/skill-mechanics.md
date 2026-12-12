# Skill mechanics

Skill-specific packaging, invocation, and splitting rules. Universal writing principles live in [`../SKILL.md`](../SKILL.md); agent execution levers live in [`agent-docs.md`](agent-docs.md).

## Invocation choice

Default to **user-invoked** when the user must explicitly invoke the skill by name. Write `description` as a one-line summary for the user and omit the trigger list.

Choose **model-invoked** when the agent needs to recognize the task on its own or another skill needs to invoke it. Include each distinct trigger in `description`, following the [context pointer guidelines](agent-docs.md#context-pointers-and-the-two-loads). Users can still invoke the skill directly.

Automatic discovery takes up context even on unrelated tasks. Explicit invocation relies on the user to remember which skill to call.

If several skills need to invoke the same reference, make it a model-invoked skill. Two user-invoked skills can't invoke each other, so link both to a shared Markdown file when they need the same material.

## Invocation settings

| Platform | File | Field path | Value for user-invoked skills |
| --- | --- | --- | --- |
| Claude Code | `SKILL.md` frontmatter | `disable-model-invocation` | `true` |
| Codex | `agents/openai.yaml` | `policy.allow_implicit_invocation` | `false` |

Omit these settings for model-invoked skills.

## Splitting by invocation

Split off a separate model-invoked skill only when it owns a distinct leading word or trigger that should fire independently, or when other skills must invoke it on its own. Each new model-invoked skill adds a permanent always-loaded description, so independent reach must earn its context load.

## Router skills

When user-invoked skills accumulate past comfortable human recall, cure the cognitive load with a **router skill**: one user-invoked skill that lists the others and states when to reach for each, reducing many names to remember down to one. A router skill can only guide the human to invoke a user-invoked target; it cannot trigger skills that disallow implicit invocation.

## Directory layout

Place the entry point at the skill root and group auxiliary files by role:

```text
<skill-name>/
├── SKILL.md           # Entry point: core steps/reference + branch pointers
├── agents/
│   └── openai.yaml    # Optional Codex UI and invocation policy metadata
├── references/        # Disclosed markdown reference (kebab-case)
├── scripts/           # Optional executable helpers
└── assets/            # Optional static templates or media
```
