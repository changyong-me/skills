# Architecture

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/48669ee2546d78385e7ef9373fa389050f03b910)
- `pstack/skills/architect/SKILL.md` Compare two designs from the caller's perspective.
- `pstack/skills/poteto-mode/SKILL.md` Trigger the comparison across function boundaries.
- `pstack/skills/principle-laziness-protocol/SKILL.md` Move a decision repeated across callers into one module.
- `pstack/skills/principle-foundational-thinking/SKILL.md` Choose data structures for the most common reads and writes.
- `pstack/skills/principle-model-the-domain/SKILL.md`
- `pstack/skills/principle-type-system-discipline/SKILL.md`
- `pstack/skills/typescript-best-practices/SKILL.md` When to require a nonempty list.
- `pstack/skills/principle-boundary-discipline/SKILL.md`
- `pstack/skills/principle-minimize-reader-load/SKILL.md` State scope and forwarding layers.
- `pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md`
- `pstack/skills/principle-make-operations-idempotent/SKILL.md`
- `pstack/skills/principle-subtract-before-you-add/SKILL.md` Speculative validation.
- `pstack/skills/principle-fix-root-causes/SKILL.md` Distinguish a legitimate state from a broken invariant before adding a guard.
- `pstack/skills/principle-redesign-from-first-principles/SKILL.md`
- `pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md`

## Overrides

Generalize the TypeScript nonempty list example across languages. Leave delegation to the caller even where `architect` requires an arena for large or contested designs.
