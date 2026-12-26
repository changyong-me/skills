# Create verification

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/create-verification-skill/SKILL.md` Isolated launch, skill generation and an end-to-end check of one feature with evidence retained after cleanup.
- `pstack/skills/create-verification-skill/references/feature-map-example/README.md` The feature index, baseline and reset steps, four required headings and evidence per entry point.
- `pstack/skills/create-verification-skill/references/feature-map-example/create-note.md` Confirming persistence by reopening a saved item from a second view.
- `pstack/skills/create-verification-skill/references/feature-map-example/search.md` Alternate entry points and waiting for search to finish before reporting no matches.

## Overrides

- `create-verification-skill` writes to `.cursor/skills/`. `create-verification` uses the project's local skill directory.
