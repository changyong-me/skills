# Agent instructions

## Review each claim

List every instruction file, rule, skill, and architecture or spec document agents use in scope. For each file, classify every claim separately.

- If it repeats code, types, package scripts, or checks the repo already runs, point to the source and recommend removing the duplicate.
- If the repo can enforce it, identify where and how.
- If it takes judgment, explain who needs it and when.

## Revise the instructions

Remove duplicates and turn enforceable rules into code or checks. Check that the rule catches a real violation and passes on the fix. Then delete the instruction. Keep operational, runtime, and security safeguards in place until verified code enforces them.

Use `tech-writing` to revise the instructions you keep. Keep root instructions short and move task-specific guidance into a skill or a rule scoped to the relevant paths.
