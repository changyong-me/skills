# Task briefs

Reference for writing executable work contracts: issues, specs, handoffs, PR follow-ups, and subagent task briefs. The implementer executes against the brief alone, so carry over every decision the work depends on. If a subagent task brief also carries ordered steps, read [`agent-docs.md`](agent-docs.md) as well.

Let the surface dictate the format: an issue, an RFC, and a one-paragraph subagent task brief do not share one rigid template. Include every applicable element below regardless of shape.

## Contract elements

Include each element below that applies, applying the universal rules in [`../SKILL.md`](../SKILL.md):

1. **Starting state**: match the surface. For fresh work (issue, new spec, new task), describe the status quo or concrete reproduction. For in-flight work (PR follow-up, branch continuation), summarize what the existing diff already covers and isolate only the remaining gaps.
2. **Desired behavior**: cover edge cases and error paths, leaving internal implementation structure to fresh codebase exploration.
3. **Durable anchors**: name the types, signatures, CLI flags, schemas, or invariants involved. In a same-turn subagent task brief, pointing at an active artifact to read now is fine while keeping the requirement behavioral.
4. **Verification criteria**: state binary done conditions as command output, exit codes, state invariants, or test cases.
5. **Out of scope**: name tempting adjacent changes that remain untouched.

## Contrasts

| Principle | Weak | Strong |
| --- | --- | --- |
| Durable anchors | "Add a `timeout` field on line 42 of `src/config/types.ts`." | "`ClientConfig` accepts an optional `timeoutMs: number`, defaulting to 5000." |
| Behavioral contract | "Add a `switch` statement in the main request handler." | "Unsupported media types return HTTP 415 with `{ error: string }` JSON." |
| In-flight scope | "Finish the `--json` PR." | "Happy-path `--json` output works; emit `{ error: string }` on error paths with unchanged exit codes and add success + error tests." |
| Checkable criteria | "Pagination works properly." | "Empty pages return `{ items: [], nextCursor: null }`; invalid cursors return HTTP 400." |
| Scope boundary | _(unmentioned)_ | "Out of scope: cursor encryption, changing default page size, other endpoints." |

## Compact shape (subagent task brief)

A short subagent task brief compresses the applicable elements into prose without heavy headings:

```markdown
Audit `parseConfig` and its callers for silent fallbacks on malformed env vars.

**Desired outcome:** Surface every site where an invalid env value is coerced
or ignored instead of raising a validation error, naming the symbol, env var,
observed fallback, and expected error.

**Scope:** Read-only audit limited to config parsing and startup validation;
leave repository files untouched.

**Done when:** Every finding is listed in a table, or you explicitly confirm
that all parsed env vars fail fast with no silent fallbacks.
```
