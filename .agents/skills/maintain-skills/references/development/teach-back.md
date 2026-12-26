# Teach-back

## Sources

[cursor/plugins](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1)

- `pstack/skills/in-your-own-words/SKILL.md` Restating the user's problem and desired outcome in the agent's own words.

[mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194)

- `skills/productivity/grilling/SKILL.md` Looking up missing facts when a question depends on them and working in rounds until the user confirms a shared understanding.

## Overrides

- `grilling` asks questions in rounds to resolve every design decision. `teach-back` revises the explanation after each correction and stops when the user confirms the problem and goal.
