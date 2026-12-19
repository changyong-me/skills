# Task briefs

Make the brief executable on its own. Match the format to the destination. For ordered subagent steps, use [agent instructions](agent-docs.md).

- Describe the current behavior or reproduction. For ongoing work, separate what the diff covers from what remains.
- Specify outcomes, edge cases and errors. Leave implementation choices open.
- Name stable types, flags, schemas or invariants. For immediate assignments, link directly to current work.
- Define success through output, exit codes, state or tests. Exclude tempting adjacent work.

## PR follow-up

`--json` works on success. On failure, emit `{ error: string }` without changing exit codes. Test both paths. Leave plain text output alone.

## Subagent brief

Audit `parseConfig` and startup validation read-only. For every malformed environment variable silently ignored or coerced, report the symbol, variable, fallback and expected error in a table. If none, confirm every invalid value fails fast.
