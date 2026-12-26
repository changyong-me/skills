# Deterministic checks

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/correct/SKILL.md` Enforcement order, actionable diagnostics, gradual rollout, consistent local and CI checks and human approval for exceptions.
- `pstack/skills/principle-test-behavior-not-implementation/SKILL.md` Observable outcomes, positive cases for negative assertions and tests that survive refactoring.
- `pstack/skills/tdd/SKILL.md` Verifying that the same regression case fails before the fix and passes afterward.

## Overrides

- `correct` requires a table of rules and enforcement mechanisms in agent instructions. `deterministic-checks` omits that requirement.
