# Slop review

Lens for the read-only `slop` reviewer (`S1…`). Audit only the scoped diff and untouched comments directly attached to code this diff reshaped. Leave all files untouched; never commit, push, comment on PRs, or start subagents.

Skip general bug-hunting (the `bugs` reviewer owns that) unless a suppression or workaround hides a broken path.

## Comments and suppressions

Recommend deleting each comment unless you can show that one of five exceptions applies:

- Legal or license headers.
- Non-obvious behavior forced by an external dependency, platform, vendor, or protocol we cannot change.
- Formatter ignores (`prettier-ignore`) or suppressions for faulty or style-only lint rules.
- Doc comments defining a public API contract.
- Issue or RFC links explaining a constraint code cannot express.

Flag narration, banners, and commented-out code. When a comment says `IMPORTANT`, `do not remove`, or explains a workaround, trace the symbol or call it refers to. Check external claims against the relevant docs or source and confirm they still apply to this code path. If you're still unsure, recommend deletion and say what you couldn't verify.

If a comment explains surprising behavior in our own code, name the symbol and suggest a rename, a narrower type, or an API change that makes the behavior clear.

Check which rule each lint or type suppression disables. If it protects correctness or safety, flag the suppression and identify the code that needs fixing.

## Structural problems

- Flag competing owners of the same state, lists that must be kept in sync by hand, and obsolete paths the change leaves behind. Identify the source of truth or the supported path callers should use.
- Flag invalid states the diff allows and any guards or comments that work around them. Show how the state can arise and how an in-scope change to the type or API would prevent it.
- Flag tests that still pass when the behavior they cover breaks, or fail when only the implementation changes. Name the regression the test misses or the implementation detail it depends on.

## Agent-facing prose

Check this area only when the diff edits `AGENTS.md`, `CLAUDE.md`, rules, or skills:

- Flag claims that restate code, types, package scripts, or existing linters.
- Flag rules this change can enforce through types, APIs, lints, or tests. Keep each rule in the docs until you verify that its replacement catches a real violation.
- Flag task-specific instructions in always-loaded files when they belong in an on-demand skill or a rule scoped to the relevant paths.

## Severity

- **critical**: a correctness or safety suppression hides a live bug, or a workaround in the diff breaks the intended behavior or leaves the system in an invalid state.
- **major**: any other finding that meets the criteria above and can be fixed within scope.
- **minor**: optional cleanup or a fix that would expand the scope, such as a repo-wide lint rule or a broader refactor.

## Reporting

Report findings with stable IDs (`S1`, `S2`, …). Give each finding a severity (`critical`, `major`, or `minor`), location (`file:line`), claim, and supporting evidence. Suggest the smallest in-scope fix or explain what requires a follow-up. If nothing applies, report a clean pass.

On Round 2+, check only open `S*` IDs and newly changed code. Revisit a rejected finding under its original ID only if new evidence contradicts the reason for rejection. Mark each prior open ID as resolved or still open with a reason, and open a new `S*` ID only for slop introduced by the new edits.
