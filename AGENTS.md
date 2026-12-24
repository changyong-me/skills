# Working on skills

Follow [documentation](skills/principles/documentation/SKILL.md) when writing or editing skills. Use sentence case for all headings, including the title.

Keep skills portable across models and harnesses. Omit model IDs, model selection rules, and harness-specific tool names.

Keep a [source map](.agents/skills/maintain-skills/SKILL.md#record-the-origin-of-each-rule) for each published skill in `.agents/skills/maintain-skills/references/<category>/<skill>.md`. Move it with the skill and update it when sources, overrides or local additions change.

Run `python3 scripts/skills.py sync` after adding a skill or changing its metadata. Run `python3 scripts/skills.py check` after any skill change.

## Plugin updates

Only when the user requests a plugin update, use Plugin Creator to update the existing private plugin `Changyong's Skills`.

Package each `skills/<category>/<skill>/` directory containing a `SKILL.md` as `skills/<skill>/`. Exclude `.agents/skills/`, which contains repository-only skills. Keep plugin manifests and archives outside this repository.
