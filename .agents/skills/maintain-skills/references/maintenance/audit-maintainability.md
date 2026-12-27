# Audit maintainability

## Sources

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/engineering/improve-codebase-architecture/SKILL.md` Frequently changed code, finding structure and recommendation strength.
- `skills/engineering/retro/SKILL.md` Navigation costs, tool use and missing information.

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/correct/SKILL.md` Evidence for each finding, the two-incident threshold for recurrence and the order of remedies.
- `pstack/skills/reflect/SKILL.md` Transcript evidence of user corrections, missing context, skipped checks and missed skill triggers.
- `pstack/skills/no-prose/SKILL.md` Assessing each claim for redundancy, enforceability and judgment.
- `pstack/skills/principle-subtract-before-you-add/SKILL.md` Assessing whether removal would solve the problem.

## Overrides

- `improve-codebase-architecture` uses one explorer. The audit runs three reviewers in parallel, one per principle skill.
- `improve-codebase-architecture` ends with an HTML report, a top pick and an interview. The audit ends with written findings.
- `improve-codebase-architecture` checks for conflicts with architecture decision records. The audit omits this step so it works without those records.
- `improve-codebase-architecture` separates files and benefits. The audit includes them in `Evidence` and `Solution`, respectively.
