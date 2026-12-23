# Review loop

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
- `skills/sol-loop/SKILL.md`

## Overrides

Replace `sol-loop`'s `Approved` and `Stuck` outcomes with `Clean` and `Escalate`. A clean review also requires no new check failures or unresolved material concerns.

Retry incomplete reviews within the round limit. Include unreviewed work alongside open findings and changed code. Repeat the full assignment when coverage is unknown.
