# Autopilot

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
- `skills/sol-loop/SKILL.md` Keyword invocation.
- `skills/full-stop/SKILL.md` Implementation through PR monitoring, automatic merge prevention, and handoff.

[cursor/plugins](https://github.com/cursor/plugins/tree/afb86ec1a63782b2fbf7c7baa77753f5b232135d)
- `pstack/skills/poteto-mode/SKILL.md` When to resume a worker.
- `pstack/skills/poteto-mode/playbooks/feature.md` Ownership and parallel work.
- `pstack/skills/poteto-mode/playbooks/opening-a-pr.md` Worktree isolation.

## Overrides

Where `full-stop` goes straight from verification to publication, require a `Clean` result from `review-loop` because we don't use PR review bots.

Skip `full-stop`'s automatic switch to draft and `WIP:` when the user questions the diff.
