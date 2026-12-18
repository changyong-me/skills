---
name: tech-writing
description: Technical writing for humans and agents. Use when writing or editing repo docs, commit messages, issues, specs, subagent prompts, AGENTS.md/CLAUDE.md, or skills.
---

# Tech writing

Reference for writing any technical document: docs, commits, issues, specs, prompts, and skills. Treat every repository artifact as **dual-audience** (read by both humans and agents) unless an agent executes it directly; when both audiences read a document, plain clarity beats agent-only compression.

- For **commit messages**, follow the repo's conventions in `git log`. State the behavioral change in the subject and explain the rationale and observable impact in the body. Leave line-level details to the diff.
- For **repository docs** such as READMEs and guides, write for readers with no session context and favor guidance that survives refactors.
- When a **skill or repo template** defines the structure of a PR description, ADR, or other artifact, follow that structure and apply the principles below to the prose.
- For **executable work contracts** such as issues, specs, handoffs, PR follow-ups, and subagent task briefs, read [`references/task-briefs.md`](references/task-briefs.md).
- For **reusable agent instructions** such as `AGENTS.md`, `CLAUDE.md`, and agent definitions, read [`references/agent-docs.md`](references/agent-docs.md).
- For **skills**, including the body, `description`, references, and layout, read [`references/agent-docs.md`](references/agent-docs.md) and [`references/skill-mechanics.md`](references/skill-mechanics.md).

## Environment as SSOT and durability

The codebase, configs, git diffs, and CLI `--help` output are live sources of truth. Prose that restates a fast lookup is a **cache**: it earns its space only when the lookup is expensive, and otherwise decays into stale **sediment**.

- Record what the environment cannot confess: _why_ a decision was made, trade-offs rejected, invariants, unwritten conventions, behavioral contracts, and gotchas.
- Anchor durable prose to stable constructs (interfaces, type names, schemas, commands, domain concepts) instead of volatile file paths, line numbers, or current internal layouts.
- Keep each meaning in a **single source of truth** (SSOT): link to the authoritative location rather than repeating the rule.

## Behavioral, not procedural

Describe **what** must hold (observable behavior, inputs/outputs, invariants, edge cases, failure modes) rather than step-by-step _how_ to implement it, unless you are writing a runnable procedure.

- State explicit scope boundaries and non-goals wherever ambiguity could invite drift or gold-plating.
- Make every requirement, claim, or completion condition independently checkable.

## Information hierarchy and co-location

- Front-load the conclusion, contract, or decision; place rationale, edge cases, and supporting detail below. Keep paragraphs short, use headings or tables for lookup, and pair abstract rules or interfaces with one minimal concrete example when readers lack context.
- **Progressive disclosure** pushes conditional or specialized material behind a clearly worded pointer so the top stays legible. Inline what every reader and path needs; disclose what only some branches reach.
- **Co-location** keeps each concept's definition, rules, and caveats under one heading so reading one part brings its neighbors with it. (Scattering fragments one meaning across sections; duplication repeats it.)
- **Sprawl** happens when a document grows past what a reader can hold at once, even when every line is live and unique. Cure it by disclosing reference behind pointers or splitting by branch or sequence.

## Clarity, density, and positive framing

- Use plain words, call each concept by one consistent name, and state specific facts or numbers over vague claims. Cut AI clichés, filler, and any claim that could appear unchanged in another project's docs.
- Frame rules **positively**: state the target behavior or state directly (`"emit JSON on stdout"`, `"keep summaries to one line"`). Reserve prohibitions for real footguns or hard guardrails, and pair each with the positive target.
- Hunt **no-ops** sentence by sentence: instructions the reader already obeys by default pay load to say nothing. When a sentence neither changes behavior nor narrows a decision, delete the entire sentence rather than trimming words from it.

## Verification bar

Before finalizing, check each section against the relevant references and the criteria below.

- Every fact lives once in one authoritative location, anchored to stable interfaces and concepts while leaving fast lookups to the environment.
- Conclusions sit at the top, related rules are co-located, and branch-only detail lives behind sharp pointers.
- Every requirement is behavioral and independently checkable, with explicit scope boundaries wherever ambiguity could mislead.
- Every sentence is concrete, project-specific, and changes understanding or behavior, framed positively with plain, consistent terms.
