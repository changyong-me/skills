# Review loop

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)

- `skills/sol-loop/SKILL.md` Scoping the diff, briefing one reviewer, verifying findings, limiting fixes and rounds, tracking open findings and reporting the outcome.

## Overrides

`sol-loop` starts on a specific user phrase and selects a default reviewer model. `review-loop` accepts a request from the user or a workflow and leaves model selection to the caller.

`sol-loop` adds a review record above the model attribution when pushing to a PR. `review-loop` reports the outcome to the user and leaves the PR body unchanged.
