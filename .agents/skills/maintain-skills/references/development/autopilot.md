# Autopilot

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/poteto-mode/playbooks/feature.md` Design ownership, the four planning tasks, delegation of coupled and independent work, verification through the affected interface, incremental commits, stacked follow-ups and reporting decisions.

## Overrides

- `Feature` uses `architect` for design and `arena` for competing implementations. `autopilot` chooses a design with `codebase-design` and assigns implementation through `delegation`.
- `Feature` calls `interrogate` when the design is contested. `autopilot` requires approval from `review-loop` for every change before publishing.
- `Feature` ends with `Opening a PR`. `autopilot` uses `pull-request` to open and monitor each PR, then hands it back to the user for merging.

## Additions

- When planning a new or revised check, `autopilot` uses `deterministic-checks` to distinguish valid cases from the failures the check should catch.
- When `verify-<app>` covers the affected path, `autopilot` uses it to follow the project's steps for testing that interface.
