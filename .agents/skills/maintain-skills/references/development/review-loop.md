# Review loop

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)

- `skills/sol-loop/SKILL.md` Scoping the diff, briefing one reviewer, verifying findings, limiting fixes and rounds, tracking open findings and reporting the outcome.

## Overrides

- `sol-loop` selects a default reviewer model. `review-loop` leaves model selection to the caller.
- `sol-loop` adds a review record above the model attribution when pushing to a PR. `review-loop` reports the outcome to the user and leaves the PR body unchanged.

## Additions

- Reviewers consult `codebase-design`, `deterministic-checks` and `documentation` as applicable so they judge changes by the same criteria used to make them.
