# Codebase design

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)
- `pstack/skills/correct/SKILL.md` Design for contributors who copy nearby examples. Restrict access to internals and remove misleading precedents.
- `pstack/skills/architect/SKILL.md` Before writing code, trace affected systems and compare two designs by ownership and caller knowledge.
- `pstack/skills/principle-laziness-protocol/SKILL.md` Consolidate repeated decisions and limit the change.
- `pstack/skills/principle-minimize-reader-load/SKILL.md` Inline forwarding layers, narrow mutable scope and derive values.
- `pstack/skills/principle-foundational-thinking/SKILL.md` Choose data structures for dominant access patterns.
- `pstack/skills/principle-model-the-domain/SKILL.md` Replace coupled flags or scattered branches when a structure rules out invalid states or removes decisions.
- `pstack/skills/principle-type-system-discipline/SKILL.md` Distinguish easily swapped values, validate at construction and derive types from schemas.
- `pstack/skills/principle-boundary-discipline/SKILL.md` Parse at the boundary and isolate business logic from frameworks.
- `pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md` Separate independent writes and coordinate only shared updates.
- `pstack/skills/principle-make-operations-idempotent/SKILL.md` Recover from partial work by reconciling current and desired state.
- `pstack/skills/principle-fix-root-causes/SKILL.md` Distinguish a valid case from a broken invariant before adding a guard.
- `pstack/skills/principle-redesign-from-first-principles/SKILL.md` Reconsider the design with the new requirement known at the outset.
- `pstack/skills/principle-subtract-before-you-add/SKILL.md` Remove redundant paths before introducing a replacement.
- `pstack/skills/blast-radius/SKILL.md` Trace consumers beyond symbol references, including stored and serialized data.
- `pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md` Coordinate internal API removal only when callers can migrate together without breaking external consumers.
- `cursor-team-kit/skills/deslop/SKILL.md` Follow local conventions, remove redundant guards and catch blocks on trusted paths, fix casts that bypass type checks and simplify nesting with early returns. Preserve behavior during cleanup unless fixing a clear bug.

## Overrides

Omit the `architect` requirement to run `arena` for large or contested designs.
