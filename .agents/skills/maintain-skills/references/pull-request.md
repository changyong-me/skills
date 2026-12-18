# Pull request

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
- `skills/file-pr/SKILL.md`
- `skills/babysit-pr/SKILL.md`
- `skills/full-send/SKILL.md` Verification, blockers, merge criteria, branch protections and queue completion.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b)
- `skills/engineering/pr/SKILL.md` Visual choices, before-and-after evidence, reversibility and blast radius.

## Overrides

Consult `architecture` for module boundary changes. Use the project's `verify-<app>` skill for covered behavior before every push, including review fixes.

Treat writing, publishing, monitoring, and merging as separate requests. Preserve author edits and draft status.

The repository's PR template takes precedence over Matt's writing guidance. Explain what survives a revert.

The local `pr-wait` returns a snapshot token. It can miss thread updates, so recheck older unresolved threads against the current head. Merge only the verified head.

After merge, remove task-created worktrees and branches only if unused and unchanged from the merged head.
