# Skill mechanics

Skill-specific packaging, invocation, and splitting rules. Universal writing principles live in [`../SKILL.md`](../SKILL.md); agent execution levers live in [`agent-docs.md`](agent-docs.md).

## Invocation choice

Default to **user-invoked** whenever a skill only runs by explicit human command; choose **model-invoked** only when the agent or another skill must reach it autonomously.

- **Model-invoked** (omit `disable-model-invocation`): keeps `description` in the agent's always-loaded context so the agent can trigger the skill autonomously and other skills can invoke it (manual human invocation still works).
  - Write `description` as a sharp model-facing context pointer carrying the distinct trigger branches (apply the pointer rules in [`agent-docs.md`](agent-docs.md)).
  - An all-reference model-invoked skill is the natural home for shared reference that multiple skills need to invoke.
- **User-invoked** (`disable-model-invocation: true` in frontmatter, and `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex): blocks implicit agent invocation and cross-skill calls so only explicit human invocation (typing the skill name or `$skill`) runs it.
  - Trades context load for cognitive load (the human is the index; in Claude Code, `description` is omitted from agent context).
  - Write `description` as a concise one-line human summary with trigger lists stripped.

When two user-invoked skills share reference, neither can invoke the other: place the shared material in a plain external file and link to it directly from both skills.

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
