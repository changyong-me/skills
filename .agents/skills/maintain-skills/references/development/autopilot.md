# Autopilot

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/poteto-mode/playbooks/feature.md` Design ownership, planning, delegation, interface testing, incremental commits and stacked PRs.
- `pstack/skills/poteto-mode/playbooks/multi-phase-plan.md` One change with its own evidence per PR, independent branches off trunk and dependency order for stacked PRs.
- `pstack/skills/principle-sequence-verifiable-units/SKILL.md` Verify each unit before starting the next, even when a tool makes the edits.

## Overrides

- `Feature` uses `architect` for design and `arena` for competing implementations. `autopilot` chooses a design with `codebase-design` and assigns implementation through `delegation`.
- `Feature` ends with `Opening a PR`. `autopilot` uses `pull-request` to open and monitor each PR, then hands it back to the user for merging.

## Additions

- When planning a new or revised check, `autopilot` uses `deterministic-checks` to distinguish valid cases from the failures the check should catch.
- When `verify-<app>` covers the affected path, `autopilot` uses it to follow the project's steps for testing that interface.
- We don't use Bugbot, so `autopilot` requires approval from a separate `review-loop` before publishing each PR. Reviews for independent PRs run in parallel.
