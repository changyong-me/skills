# Documentation

## Inspect comments

Review every comment in scope. Flag narration, stale examples, commented-out code and explanations of workarounds. Trace warnings such as `do not remove` to the symbol and constraint they describe.

Preserve license notices, execution and formatting directives, public contracts and verified external constraints. Check linked issues and specifications for restrictions the code cannot express.

For surprising behavior the project controls, identify the code that makes the explanation necessary.

## Review instructions

Check each claim in agent instructions, rules, skills, specifications and design docs against current behavior.

- **Redundancy.** What does the code or configuration already tell readers? What rationale, exception or consequence would they lose without the text?
- **Enforcement.** Where must someone remember the rule? Trace what prevents a violation or show how one could pass. Flag operational and safety rules that rely on text alone.
- **Judgment.** Which decisions depend on context? Who makes them and where would they look for guidance?

Trace repeated searches, missed skills and information the user had to supply. Check links, skill descriptions and examples to distinguish missing guidance from guidance the reader never found.
