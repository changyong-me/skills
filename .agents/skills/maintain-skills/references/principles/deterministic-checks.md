# Deterministic checks

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)
- `pstack/skills/correct/SKILL.md` Choose where to enforce a rule, give actionable diagnostics, limit new violations and reproduce failures locally and in CI. Require human approval for each exception and record its reason and expiry date on the offending line.
- `pstack/skills/principle-test-behavior-not-implementation/SKILL.md` Check observable outcomes, distinguish broken behavior from internal changes and pair negative claims with positive cases.
- `pstack/skills/tdd/SKILL.md` Reproduce regressions before the fix, verify the failure reason and rerun afterward. Avoid brittle tests and preserve the required behavior.

## Overrides

Omit the `correct` requirement to maintain a table of rules and their enforcement mechanisms in agent instructions.
