# Audit maintainability

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/correct/SKILL.md` Two incidents establish recurrence. Remedies start with design, then checks, then written guidance.
- `pstack/skills/reflect/SKILL.md` Transcript evidence of user corrections, missing context, skipped checks and missed skill triggers.
- `pstack/skills/no-prose/SKILL.md` Assessing each claim for redundancy, enforceability and judgment.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/engineering/improve-codebase-architecture/SKILL.md` Reviewing frequently changed code and choosing a top recommendation.
- `skills/engineering/improve-codebase-architecture/HTML-REPORT.md` Short titles, affected files, problem statements, proposed changes and expected benefits.
- `skills/engineering/retro/SKILL.md` Navigation costs, tool use, missing information and disconnected checks.

## Overrides

- `improve-codebase-architecture` uses one explorer. The audit runs three reviewers in parallel, one per principle skill.
- `improve-codebase-architecture` rates recommendation strength. The audit rates each finding by severity (`Critical`, `Major` or `Minor`).
- `improve-codebase-architecture` presents HTML diagrams and starts an interview. The audit ends with a written report.
- `improve-codebase-architecture` checks for conflicts with architecture decision records. The audit omits this step so it works without those records.
- `HTML-REPORT.md` separates files, diagrams and benefits. The audit puts file references in `Evidence` and benefits in `Solution`.
- `correct` applies fixes and updates a rule table. The audit only recommends fixes.
- `reflect` limits proposals to skills used in the session. The audit also covers design and deterministic checks.
- `no-prose` edits documents and runs blinded trials. The audit stops at reporting findings.
