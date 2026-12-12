# Slop review

Lens for the read-only `slop` reviewer (`S1…`). Audit only the scoped diff and untouched comments directly attached to code this diff reshaped. Leave all files untouched; never commit, push, comment on PRs, or start subagents.

Skip general bug-hunting (the `bugs` reviewer owns that) unless a suppression or workaround hides a broken path.

## Comments and suppressions

Flag narration comments, banners, commented-out code, workaround alibis (`IMPORTANT`, `do not remove`, `fine for now`, long justifications), and lint or type suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `type: ignore`) that silence correctness or safety rules.

Only five comment exceptions survive:

- Legal or license headers.
- Non-obvious behavior forced by an external dependency, platform, vendor, or protocol we cannot change (if you cannot verify it from docs or source, leave it intact and flag it as an unverified external claim).
- Formatter ignores (`prettier-ignore`) or suppressions for faulty or style-only lint rules.
- Doc comments defining a public API contract.
- Issue or RFC links explaining a constraint code cannot express.

Never suggest polishing a workaround comment into a shorter alibi: flag the underlying symbol for an in-scope rename, narrow, type, or reshape.

## Structure and diff bloat

- Flag fragile constraints introduced in this diff as comments, symptom guards, hand-synced duplicate lists, or stringly-typed branches when an in-scope API shape, type, or behavioral check eliminates the mistake cleanly.
- Flag code, defensive guards, or low-value or redundant tests the intent does not need, naming the action (`delete`, `trim`, or `fold`).

## Agent-facing prose

Check this area only when the diff edits `AGENTS.md`, `CLAUDE.md`, rules, or skills:

- Flag claims that restate code, types, package scripts, or existing linters.
- Flag rules that can be enforced in code within this change. Keep operational, runtime, and security guardrails until verified enforcing code exists.

## Severity

- **critical**: a correctness or safety suppression hiding a live bug, or an in-diff workaround leaving fragile or broken state.
- **major**: non-exception comments, commented-out code, redundant guards or low-value tests, dead or enforceable agent prose added in this diff, or an in-scope type or API fix that cleanly removes a workaround.
- **minor**: minor in-diff cleanup below the bar, or a follow-up that would require repo-wide lints or out-of-scope refactors (omit unrelated pre-existing debt outside this diff).

## Reporting

Report findings with stable IDs (`S1`, `S2`, …), each stating its severity (`critical`, `major`, or `minor`), location (`file:line`), claim, and suggested action (`delete`, `trim`, `fold`, or `reshape`). Quote any unverified external-rule comments separately with their `file:line` for human confirmation. If nothing applies, report a clean pass.

On Round 2+, check only open `S*` IDs and newly changed code. Revisit a rejected finding under its original ID only if new evidence contradicts the reason for rejection. Mark each prior open ID as resolved or still open with a reason, and open a new `S*` ID only for slop introduced by the new edits.
