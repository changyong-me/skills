# Pull request

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/poteto-mode/playbooks/opening-a-pr.md` Change scope, commit sequencing, title format, body length, stacked follow-ups and opening for review.
- `pstack/skills/poteto-mode/playbooks/babysit.md` Blocker order, branch ownership, CI retries and handoff.
- `pstack/skills/poteto-mode/scripts/watch-pr/cli.ts` Single-PR polling, draft handling, error limit, interval and timeout.
- `pstack/skills/poteto-mode/scripts/watch-pr/github.ts` GitHub PR facts, review threads, check lookup and fallback, and the head commit's check status.
- `pstack/skills/poteto-mode/scripts/watch-pr/policy.ts` Blocker priority, pending checks, retry delays and limits, readiness and exit codes.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/engineering/pr/SKILL.md` Visual summary, before-and-after evidence, reversibility and blast radius.

## Overrides

- `Opening a PR` starts from a worktree off trunk and runs `deslop` before committing. This skill prepares an existing change and skips both steps.
- `Opening a PR` defines six body sections. This skill uses the three sections from Matt's `pr`.
- Matt's `pr` takes terminology from `GLOSSARY.md`. This skill does not require a project glossary.
- `Opening a PR` and `Babysit` support GitHub and Origin. This skill uses the GitHub CLI only.
- `Babysit` offers three modes and handles review threads. This skill keeps only continuous monitoring and stops to report unresolved threads with links.
- `watch-pr` can infer the current PR and monitor stacks and queued merges. This watcher requires a GitHub PR URL and monitors only that PR.
- pstack treats `Code Review Gate` as an approval check. This watcher applies the same CI rules to every check name.

## Additions

If the PR head changes during a poll, retry the query to avoid combining results from different commits.
