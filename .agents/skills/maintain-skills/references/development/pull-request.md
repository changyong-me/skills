# Pull request

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/poteto-mode/playbooks/opening-a-pr.md` Change scope, commit sequencing, title format, body length, stacked follow-ups and opening for review.
- `pstack/skills/poteto-mode/playbooks/babysit.md` Branch ownership, conflicts before CI, flaky checks, approval and handoff.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/engineering/pr/SKILL.md` Visual summary, before-and-after evidence, reversibility and blast radius.

## Overrides

- `Opening a PR` starts from a worktree off trunk and runs `deslop` before committing. This skill prepares an existing change and skips both steps.
- `Opening a PR` defines six body sections. This skill uses the three sections from Matt's `pr`.
- Matt's `pr` takes terminology from `GLOSSARY.md`. This skill does not require a project glossary.
- `Opening a PR` and `Babysit` support GitHub and Origin. This skill uses the GitHub CLI only.
- `Babysit` offers three modes. This skill keeps only continuous monitoring of a PR or stack until it's ready to merge.
- `Babysit` handles review threads before CI. This skill waits for required approvals but leaves review threads out of monitoring.

## Additions

- Link dependent PRs with `gh stack link` so GitHub applies the stack base's required reviews and status checks to each PR.
