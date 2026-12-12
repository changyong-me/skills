# Skills

Personal collection of agent skills for software engineering, workflow orchestration, and codebase maintenance.

## Installation

Use the [skills CLI](https://skills.sh/) to choose which skills to install and which agents to install them for.

```sh
npx skills add changyong-me/skills
```

## Approach

Skills in this repo draw from three complementary collections:

- **Workflows** ([`tstack`](https://github.com/t3dotgg/tstack)): end-to-end delivery workflows (reviewing, filing, babysitting, and shipping changes) with tight scope defense.
- **Philosophy** ([`pstack`](https://github.com/cursor/plugins/tree/main/pstack)): fix root causes, strip AI slop, and encode constraints in architecture, types, lints, and verification checks rather than comments or prose.
- **Craft** ([`mattpocock/skills`](https://github.com/mattpocock/skills)): small, composable, model-agnostic skills with progressive disclosure and clear, readable outputs.

## Layout

Each skill lives in `skills/<category>/<skill-name>/`.

- [`engineering/`](skills/engineering/) covers technical writing, architecture, code review, and pull requests.
- [`workflow/`](skills/workflow/) covers intent clarification, prototyping, and autonomous runs.
- [`maintenance/`](skills/maintenance/) covers ongoing codebase health and verification.
