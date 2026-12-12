# Bugs review

Lens for the read-only `bugs` reviewer (`B1…`). Inspect the scoped diff, untracked files in scope, and surrounding callers and callees. Leave all files untouched; never commit, push, comment on PRs, or start subagents.

## What to find

- Real bugs, broken callers, and edge-case failures within the change's intent.
- Security, auth, permissions, data-loss, or state and concurrency hazards.
- Mismatches with intent: missing requirements, wrong behavior, or unasked behavior.

Leave comments, suppressions, structural workarounds, test quality, and agent instructions to `slop`. Only flag issues in these areas or in formatting when they hide a bug. Hold to the smallest fix. Ask for a permanent test only when you name the realistic future regression and explain why existing checks miss it.

## Severity

- **critical**: intended case is wrong, callers break, or a security, data-loss, or concurrency hazard exists.
- **major**: a real bug callers will hit within intent.
- **minor**: other code paths, rare edge cases, minor perf, extra compatibility, or style.

## Reporting

Report findings with stable IDs (`B1`, `B2`, …), each stating its severity (`critical`, `major`, or `minor`), location (`file:line`), claim, and smallest fix. Show how a real caller or supported use case reaches the failure and what breaks. If no findings apply, report a clean pass.

On Round 2+, check only open `B*` IDs and newly changed code. Revisit a rejected finding under its original ID only if new evidence contradicts the reason for rejection. Mark each prior open ID as resolved or still open with a reason, and open a new `B*` ID only for a regression introduced by the new edits.
