# Skills

Personal collection of agent skills for software engineering, workflow orchestration, and codebase maintenance.

## Categories

| Category | Purpose | Skills |
| --- | --- | --- |
| [Principles](skills/principles/) | Prevent mistakes through code design, catch remaining errors with deterministic checks, and document what requires judgment. | [codebase-design](skills/principles/codebase-design/SKILL.md), [deterministic-checks](skills/principles/deterministic-checks/SKILL.md), [documentation](skills/principles/documentation/SKILL.md) |
| [Development](skills/development/) | Clarify goals, prototype designs, delegate work, review changes, and manage pull requests. | [teach-back](skills/development/teach-back/SKILL.md), [prototype](skills/development/prototype/SKILL.md), [delegation](skills/development/delegation/SKILL.md), [pull-request](skills/development/pull-request/SKILL.md), [review-loop](skills/development/review-loop/SKILL.md), [autopilot](skills/development/autopilot/SKILL.md) |
| [Maintenance](skills/maintenance/) | Audit repositories and coding sessions, and keep project verification skills up to date. | [audit-maintainability](skills/maintenance/audit-maintainability/SKILL.md), [create-verification](skills/maintenance/create-verification/SKILL.md), [maintain-verification](skills/maintenance/maintain-verification/SKILL.md) |

## Approach

Skills in this repo draw from three complementary collections.

- **Review** ([`tstack`](https://github.com/t3dotgg/tstack))\
  Have an independent reviewer check the change. Verify each finding, keep fixes within scope, and revisit open issues and changed code.
- **Philosophy** ([`pstack`](https://github.com/cursor/plugins/tree/main/pstack))\
  Design the codebase so agents do the right thing by default. Automate checks, verify behavior, and reserve prose for decisions that require judgment.
- **Craft** ([`mattpocock/skills`](https://github.com/mattpocock/skills))\
  Write small, composable skills that work across models. Keep essential instructions in the main file and link to details where agents need them.
