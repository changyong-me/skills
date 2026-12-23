# Engineering audit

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

Replace the single explorer in `improve-codebase-architecture` with exactly three parallel reviewers, one per area. Each reviewer lists relevant files and tracks progress across batches. The lead checks coverage and reasons for gaps, then returns unfinished work to the same reviewers until complete or blocked.

The lead reviews the full session, verifies findings and groups them by root cause. Treat avoidable maintenance work as a finding even when behavior is correct. Assess what removal would lose before proposing additions. Weigh ongoing maintenance cost alongside impact and likelihood of failure.

Keep the audit read-only. Report recommendations instead of applying fixes, maintaining a rule table or editing skills. Review comments across the requested scope, beyond the current diff. Assess redundancy, enforcement and judgment independently for each claim. Skip blinded documentation experiments.

Apply the same evaluation criteria to repository and session findings. Allow session findings to lead to design and check changes beyond the skills used in the session. Report candidates directly without requiring an HTML file or a follow-up design interview.
