# Skills

Personal collection of agent skills for software engineering, workflow orchestration, and codebase maintenance.

## Categories

| Category | Purpose | Skills |
| --- | --- | --- |
| [Engineering](skills/engineering/) | Design software, write technical docs, review changes, and manage pull requests. | [architecture](skills/engineering/architecture/SKILL.md), [tech-writing](skills/engineering/tech-writing/SKILL.md), [review-loop](skills/engineering/review-loop/SKILL.md), [pull-request](skills/engineering/pull-request/SKILL.md) |
| [Workflow](skills/workflow/) | Clarify the goal, prototype a design, or take a change through to a merge-ready pull request. | [restate](skills/workflow/restate/SKILL.md), [prototype](skills/workflow/prototype/SKILL.md), [autopilot](skills/workflow/autopilot/SKILL.md) |
| [Maintenance](skills/maintenance/) | Prevent recurring mistakes and keep project verification skills up to date. | [improve-codebase](skills/maintenance/improve-codebase/SKILL.md), [create-verification](skills/maintenance/create-verification/SKILL.md), [maintain-verification](skills/maintenance/maintain-verification/SKILL.md) |

To run a workflow or maintenance skill, say its name with spaces, such as `restate` or `improve codebase`.

## Approach

Skills in this repo draw from three complementary collections:

- **Workflows** ([`tstack`](https://github.com/t3dotgg/tstack)): end-to-end delivery workflows (reviewing, filing, babysitting, and shipping changes) with tight scope defense.
- **Philosophy** ([`pstack`](https://github.com/cursor/plugins/tree/main/pstack)): fix root causes, strip AI slop, and encode constraints in architecture, types, lints, and verification checks rather than comments or prose.
- **Craft** ([`mattpocock/skills`](https://github.com/mattpocock/skills)): small, composable, model-agnostic skills with progressive disclosure and clear, readable outputs.
