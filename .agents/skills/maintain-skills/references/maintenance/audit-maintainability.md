# Audit maintainability

## Sources

[mattpocock/skills](https://github.com/mattpocock/skills/tree/9ea1c1c10c8cb59cb34d2f9f3c9f20199c144280)
- `skills/engineering/improve-codebase-architecture/SKILL.md` Explore frequently changed code with fresh context. Check coupling, testability and reasons to revisit design decisions.
- `skills/engineering/codebase-design/SKILL.md` Caller knowledge and the deletion test.
- `skills/engineering/retro/SKILL.md` Navigation, tool costs, access to evidence and missing or disconnected automation.

[cursor/plugins](https://github.com/cursor/plugins/tree/48669ee2546d78385e7ef9373fa389050f03b910)
- `pstack/skills/correct/SKILL.md` Recurring mistakes and the order of remedies.
- `pstack/skills/principle-subtract-before-you-add/SKILL.md` Identify unnecessary complexity and consider removal or simplification before adding anything.
- `cursor-team-kit/skills/deslop/SKILL.md` Defensive code, casts, nesting and local conventions.
- `pstack/skills/no-comments/SKILL.md` Trace warnings and suppressions to their causes. Consider simple deletions before redesign.
- `pstack/agents/comment-sicko.md` Reasons to preserve comments.
- `pstack/skills/no-prose/SKILL.md` Review individual claims and retain safeguards until enforcement works.
- `pstack/skills/reflect/SKILL.md` Treat the transcript as evidence and trace corrections, missing context and skipped checks.

## Overrides

Replace the single explorer in `improve-codebase-architecture` with three parallel reviewers. Report recommendations directly and skip the HTML report and follow-up interview.

Replace the default diff in `deslop` and `no-comments` with the full working tree. Recommend fixes without editing files or maintaining the `correct` rule table.

Replace the exclusive categories in `no-prose` with separate assessments of redundancy, enforcement and judgment. Skip blinded ablation.

Extend `reflect` beyond edits to skills used in the session. Include design and automated checks.
