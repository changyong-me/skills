# Autopilot

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
- `skills/full-stop/SKILL.md` Implementation through PR monitoring, automatic merge prevention, and handoff.

[cursor/plugins](https://github.com/cursor/plugins/tree/48669ee2546d78385e7ef9373fa389050f03b910)
- `pstack/skills/poteto-mode/SKILL.md` When to resume a worker.
- `pstack/skills/poteto-mode/playbooks/feature.md` Ownership and parallel work.
- `pstack/skills/poteto-mode/playbooks/opening-a-pr.md` Worktree isolation.

## Overrides

Where `full-stop` goes straight from verification to publication, require a `Clean` result from `review-loop` before committing and publishing verified changes because we don't use PR review bots.

Skip `full-stop`'s automatic switch to draft and `WIP:` when the user questions the diff.
