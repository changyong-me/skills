# Delegation

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/poteto-help/references/prompting.md` Briefly stating the goal, completion check, evidence, facts and constraints. Leaving the steps to the workflow and withholding hypotheses until the agent restates the problem.
- `pstack/skills/swarm/SKILL.md` Self-contained assignments, separate outputs for parallel work and reports covering every defect the agent can demonstrate.
- `pstack/skills/principle-guard-the-context-window/SKILL.md` Summarizing large inputs for the main conversation.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/engineering/triage/AGENT-BRIEF.md` Current and desired behavior, stable interfaces, testable acceptance criteria and explicit exclusions.

## Overrides

- `AGENT-BRIEF.md` posts a comment when triage marks an issue or PR ready for an agent. `delegation` uses the brief as the issue body when recording agreed work.
