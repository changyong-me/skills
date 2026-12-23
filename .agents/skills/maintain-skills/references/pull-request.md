# Pull request

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
- `skills/file-pr/SKILL.md`
- `skills/babysit-pr/SKILL.md` Monitor CI and reviews. Pause for approval if review fixes substantially grow the diff.
- `skills/full-send/SKILL.md` Verification, blockers, merge criteria, branch protections and queue completion.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/9ea1c1c10c8cb59cb34d2f9f3c9f20199c144280)
- `skills/engineering/pr/SKILL.md` Visual choices, before-and-after evidence, reversibility and blast radius.

## Overrides

Override the latest-push cutoff in `babysit-pr` by checking older unresolved threads. Require permission to resolve threads even when rejecting a finding.

Treat Matt's PR template as guidance. The repository's template takes precedence.
