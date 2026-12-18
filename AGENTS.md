# Working on skills

Follow [tech-writing](skills/tech-writing/SKILL.md) when writing or editing skills. Use sentence case for all headings, including the title.

Keep skills portable across models and harnesses. Omit model IDs, model selection rules, and harness-specific tool names.

When a skill's upstream sources or intentional overrides change, update its source map in `.agents/skills/maintain-skills/references/<skill>.md`.

Run `python3 scripts/skills.py sync` after adding a skill or changing its metadata. Run `python3 scripts/skills.py check` after any skill change.
