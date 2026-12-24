# Skills

Personal collection of agent skills for software engineering, workflow orchestration, and codebase maintenance.

## Categories

| Category | Purpose | Skills |
| --- | --- | --- |
| [Engineering](skills/engineering/) | Design software, write technical docs, review changes, and manage pull requests. | [architecture](skills/engineering/architecture/SKILL.md), [tech-writing](skills/engineering/tech-writing/SKILL.md), [review-loop](skills/engineering/review-loop/SKILL.md), [pull-request](skills/engineering/pull-request/SKILL.md) |
| [Workflow](skills/workflow/) | Clarify the goal, prototype a design, or take a change through to a merge-ready pull request. | [restate](skills/workflow/restate/SKILL.md), [prototype](skills/workflow/prototype/SKILL.md), [autopilot](skills/workflow/autopilot/SKILL.md) |
| [Maintenance](skills/maintenance/) | Audit repositories and coding sessions, and keep project verification skills up to date. | [audit-maintainability](skills/maintenance/audit-maintainability/SKILL.md), [create-verification](skills/maintenance/create-verification/SKILL.md), [maintain-verification](skills/maintenance/maintain-verification/SKILL.md) |

## Approach

Skills in this repo draw from three complementary collections:

- **Workflows** ([`tstack`](https://github.com/t3dotgg/tstack))\
  Take a change from implementation to a merge-ready pull request. Keep fixes within scope as you address review feedback and CI failures.
- **Philosophy** ([`pstack`](https://github.com/cursor/plugins/tree/main/pstack))\
  Design the codebase so agents do the right thing by default. Automate checks, verify behavior, and reserve prose for decisions that require judgment.
- **Craft** ([`mattpocock/skills`](https://github.com/mattpocock/skills))\
  Write small, composable skills that work across models. Keep essential instructions in the main file and link to details where agents need them.
