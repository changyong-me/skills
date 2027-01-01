# Documentation

## Sources

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/productivity/writing-for-agents/SKILL.md` One source per fact, conditional links and completion criteria that cover the entire task.
- `skills/productivity/writing-for-agents/SKILL-MECHANICS.md` When to allow automatic invocation and when to split a skill.

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/technical-writing/SKILL.md` Document types, exact terminology and conditions placed before actions.
- `pstack/skills/unslop/SKILL.md` Replacing generic claims with observable effects.
- `pstack/skills/no-prose/SKILL.md` Verifying that checks catch real violations before removing the instructions they replace.
- `pstack/skills/principle-encode-lessons-in-structure/SKILL.md` Turning repeated corrections into checks or examples of mistakes that require judgment.
- `pstack/skills/principle-subtract-before-you-add/SKILL.md` Removing redundant steps, unnecessary templates and references that add no information.
- `pstack/agents/comment-sicko.md` Tracing unclear comments, deleting those without a confirmed exception and flagging confusing code.

## Overrides

- `no-prose` uses blinded trials to evaluate surviving guidance. `documentation` tests only disputed instructions by running the same task with and without them.
