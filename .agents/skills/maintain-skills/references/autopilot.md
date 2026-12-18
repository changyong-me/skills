# Autopilot

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
- `skills/full-stop/SKILL.md` Implementation through PR monitoring, automatic merge prevention, and handoff.

[cursor/plugins](https://github.com/cursor/plugins/tree/afb86ec1a63782b2fbf7c7baa77753f5b232135d)
- `pstack/skills/poteto-mode/SKILL.md` When to resume a worker.
- `pstack/skills/poteto-mode/playbooks/feature.md` Ownership and parallel work.
- `pstack/skills/poteto-mode/playbooks/opening-a-pr.md` Worktree isolation.

## Overrides

Have implementers use the project's `verify-<app>` skill for covered behavior.

The lead selects fixes and delegates all implementation, including review fixes. Split work only when independent writes make parallel work worthwhile.

Require a clean `review-loop` before publishing through `pull-request`. A question about the diff alone does not authorize changing the PR title or draft status.
