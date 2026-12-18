# Pull request

## Sources

[t3dotgg/tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414)
- `skills/file-pr/SKILL.md`
- `skills/babysit-pr/SKILL.md`
- `skills/full-stop/SKILL.md` Stop when only human approval remains.
- `skills/full-send/SKILL.md` Merge criteria, branch protections, and queue completion.

[cursor/plugins](https://github.com/cursor/plugins/tree/afb86ec1a63782b2fbf7c7baa77753f5b232135d)
- `pstack/skills/principle-prove-it-works/SKILL.md` Verify the actual behavior even when CI passes.
- `pstack/skills/principle-fix-root-causes/SKILL.md` Reproduce the failure before fixing its cause.
- `pstack/skills/technical-writing/SKILL.md` One-minute descriptions with links to logs.
- `pstack/skills/poteto-mode/playbooks/babysit.md` Retry a transient CI failure once.
- `pstack/skills/poteto-mode/playbooks/worktree-cleanup.md` Skip dirty worktrees and those still in use.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/61703f8f71d668e40369940cc95e0d758d02e67b)
- `skills/engineering/pr/SKILL.md` Fallback template and visual choices.

## Overrides

Treat writing, publishing, monitoring, and merging as separate requests. Preserve author edits and draft status. Prefer the repository template. Explain what survives a revert.

The local `pr-wait` returns a snapshot token. It can miss thread updates, so recheck older unresolved threads against the current head. Merge only the verified head. After merge, clean up only branches and worktrees this task created.
