# Skill mechanics

## Invocation

Default to explicit invocation with only a one-line summary in `description`. Set both fields for user-invoked skills and omit both for automatic invocation.

| File | Field | Value |
| --- | --- | --- |
| `SKILL.md` frontmatter | `disable-model-invocation` | `true` |
| `agents/openai.yaml` | `policy.allow_implicit_invocation` | `false` |

Create an automatic skill only for a distinct task the agent should recognize or when another skill must invoke it. Include each [trigger](agent-docs.md) in the description.

For material shared by explicit skills, link both to one Markdown file. If users struggle to remember skill names, offer an explicit index skill that explains when to invoke each. Users still invoke explicit targets themselves.

## Layout

Keep core steps and conditional links in `SKILL.md`, optional UI and invocation metadata in `agents/openai.yaml`, kebab-case Markdown guides in `references/`, executable helpers in `scripts/` and templates or media in `assets/`.
