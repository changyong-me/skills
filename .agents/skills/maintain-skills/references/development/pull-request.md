# Pull request

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)

- `skills/file-pr/SKILL.md` Checking for an existing PR, reviewing the diff, choosing a title, screening for private information, opening for review and limiting follow-up comments.
- `skills/babysit-pr/SKILL.md` Using one watcher per PR, handling rate limits, evaluating new feedback, keeping fixes small, verifying changes, rebasing and merging only on request.
- `skills/babysit-pr/scripts/pr-wait` Selecting CI checks, waiting for stable results and treating unresolved threads as blockers.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/engineering/pr/SKILL.md` Writing a visual summary, showing before-and-after evidence and describing reversibility and blast radius.

## Overrides

The default `babysit-pr` watcher waits for Greptile or Macroscope and treats CodeRabbit as advisory. In `pull-request`, the agent uses the repository's review requirements to decide which reviews must finish before the PR is ready.

By default, `pr-wait` checks readiness while it watches the PR. `pr-wait.py` only reports a state token. The agent checks readiness before waiting and waits only while CI or a required review is pending.
