# Documentation

## Sources

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)
- `skills/productivity/writing-for-agents/SKILL.md` Place guidance at the point of use, specify completion across the full scope and remove redundant instructions.
- `skills/productivity/writing-for-agents/SKILL-MECHANICS.md` Choose invocation and split skills by independent triggers or shared use.

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)
- `pstack/skills/technical-writing/SKILL.md` Match the document to its purpose, use exact terms and put conditions before actions.
- `pstack/skills/unslop/SKILL.md` Replace interchangeable claims with specific behavior.
- `pstack/skills/no-prose/SKILL.md` Verify enforcement against a real violation, delete the instructions it replaces and retain only guidance that requires judgment.
- `pstack/agents/comment-sicko.md` Trace unclear comments, delete those without a confirmed exception and identify the code that made the comment necessary.

## Overrides

`no-prose` requires a blinded evaluation to justify retaining agent instructions. Leave that evaluation optional when editing documentation.
