# Codebase design

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/correct/SKILL.md` One supported path per operation, hidden internals and examples that are safe to copy.
- `pstack/skills/architect/SKILL.md` Tracing affected systems and comparing two designs before coding.
- `pstack/skills/principle-laziness-protocol/SKILL.md` Centralizing repeated decisions and limiting the size of a fix.
- `pstack/skills/principle-minimize-reader-load/SKILL.md` Removing forwarding layers, keeping state local and deriving values from one source.
- `pstack/skills/principle-foundational-thinking/SKILL.md` Choosing data structures for the most frequent reads and writes.
- `pstack/skills/principle-model-the-domain/SKILL.md` Replacing scattered branches with models that rule out invalid states.
- `pstack/skills/principle-type-system-discipline/SKILL.md` Distinct types for easily confused arguments, validation at construction and types derived from schemas.
- `pstack/skills/principle-boundary-discipline/SKILL.md` Parsing external input at the boundary and keeping business logic pure.
- `pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md` Separating independent writes and coordinating updates to shared records.
- `pstack/skills/principle-make-operations-idempotent/SKILL.md` Recovering from partial work by applying only the changes still needed.
- `pstack/skills/principle-fix-root-causes/SKILL.md` Distinguishing mishandled valid states from invalid states that should never arise.
- `pstack/skills/principle-redesign-from-first-principles/SKILL.md` Rethinking a design as if the new requirement had been known from the start.
- `pstack/skills/principle-subtract-before-you-add/SKILL.md` Removing redundant paths before adding replacements.
- `pstack/skills/blast-radius/SKILL.md` Finding API consumers through stored data, wire formats and code in other languages.
- `pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md` Retiring an API alongside caller migration when external consumers need no compatibility period.
- `cursor-team-kit/skills/deslop/SKILL.md` Local conventions, early returns, redundant error handling and casts that hide type errors.

## Overrides

- `architect` requires `arena` for large or contested designs. `codebase-design` compares two designs and leaves delegation to the caller.
