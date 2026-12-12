# Writing for agents

Agent-specific execution levers built on [`../SKILL.md`](../SKILL.md) for `AGENTS.md`, `CLAUDE.md`, agent definitions, and skills. Packaging differs; the levers do not: the goal is the same _process_ every run (low **variance**) rather than identical text. For skill packaging and invocation, also read [`skill-mechanics.md`](skill-mechanics.md).

## Context pointers and the two loads

A **context pointer** names out-of-context material and encodes when to load it (a skill `description`, an `AGENTS.md` line, a reference link). Its _wording_, not its target, controls reach. A must-have target behind a weakly worded pointer is a **variance bug**: sharpen the wording first, and inline the target only if sharpening fails.

Always-loaded pointers spend context on every turn, so prune them harder than body text: front-load the leading word, keep **one trigger per branch** (collapse synonyms), and cut identity the body already carries.

Every document and pointer spends one of two budgets: **context load** (always-loaded window cost on every turn) or **cognitive load** (the human index of what exists and when to reach for each). Cognitive load is the price of human agency, not a cost to minimize blindly: spend it where human judgment matters, remove it where it does not. A pointer trades full context load for one line; unpointed material rides entirely on cognitive load.

## Hierarchy in agent runs

Rank agent content across three rungs: **in-file steps** (ordered actions), **in-file reference** (consulted on demand; flat peer-sets are valid), and **disclosed reference** (loaded through a pointer).

When a document has steps, disclosing branch-only reference is a variance lever, not just token savings: reference left inline buries steps and turns following them into a coin-flip.

## Steps, completion criteria, and sequence splitting

Every step ends on a **completion criterion** that separates done from not-done. The strongest criteria are both checkable and exhaustive:

- **Clarity** resists **premature completion**: vague bounds (`"understanding reached"`) invite rushing, pulled forward by visible **post-completion steps**. Defend in order: sharpen the bound first; only if it is irreducibly fuzzy _and_ rushing is observed, **split by sequence** across a real context boundary (a handoff or subagent dispatch; inline calls keep later steps in context). Merging sequences reverses this protection and re-invites rushing.
- **Demand** drives latent **legwork**: `"every modified model accounted for"` forces thorough digging where `"produce a change list"` does not. Demand also binds flat reference (`"every rule verified"`) without turning reference into steps.

## Prompt mechanics

- A **leading word** is a compact concept already in model pretraining (_tracer bullets_, _fog of war_, _tight_, _red_) repeated as a token rather than a sentence. Reach for pretrained words before coining terms that cost definition tokens. Shared vocabulary across prompts, docs, and pointers anchors twice: _execution_ in the body and _invocation_ in pointers. Collapse restatements and fuzzy gates into single tokens (`"fast, deterministic, low-overhead"` → _tight_; `"a check reproducing the bug"` → _red_).
- **Negation** is a trap: prohibiting a behavior drags it into active context (_don't think of an elephant_), where the strongly activated concept overruns the weak negation modifier. Name the positive target whenever possible; when a hard guardrail requires prohibition (see [`../SKILL.md`](../SKILL.md)), pair it directly with the positive action.
- The **no-op** test is model-relative, not author-relative: settle disagreements by running the document, not by debate. Apply it to leading words too: upgrade weak defaults (_be thorough_ → _relentless_) rather than adding prose.
