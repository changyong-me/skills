---
name: review-loop
description: Iterative two-axis bugs and slop review. Use when hardening code changes you're editing before shipping or when another workflow requests a review pass.
---

# Review loop

Iterative review loop for hardening a change before (or after) opening a pull request. Two independent, read-only reviewers inspect from separate lenses:

- **Bugs**: does the change work, preserve callers, and match intent without introducing hazards?
- **Slop**: does the diff carry unnecessary comments, safety suppressions, structural workarounds, bloat, or dead agent prose?

A change can pass one axis and fail the other: bug-free code can still drown in alibi comments and symptom guards, while spotless code can break a caller. Keep both axes separate in your tracking log and final report so one never masks the other.

Treat each finding as a hypothesis. You have the final say on what to fix. Make the smallest root-cause fix that resolves verified findings. Defend scope and push back with evidence when a reviewer is wrong.

## Budget

Default 3 rounds total. Extend to 5 only when a `critical` or `major` finding remains open with concrete evidence in security, auth, permissions, data loss, or state and concurrency, or when the user asks.

Keep one **tracking log** split by axis (`B1…` for `bugs`, `S1…` for `slop`) recording each ID, severity (`critical`, `major`, or `minor`), status (`fixed`, `rejected`, `declined`), and evidence.

## Process

### 1. Pin scope and baseline

Check `git status --short` first so unrelated working-tree edits stay out of scope; if changes do not separate cleanly by path, stop and ask.

Resolve one fixed base (PR merge-base, `git merge-base HEAD origin/<default-branch>`, a user-named ref, or `HEAD` for uncommitted changes only) and confirm the scoped diff (including untracked files in scope) is non-empty. Reuse that exact diff command every round.

State intent and out-of-scope in 1 to 2 sentences, and run covering checks. Fix failures caused by this change before dispatching; note any missing or pre-failing checks for the reviewers.

### 2. Run both reviewers in parallel

Read [`references/bugs.md`](references/bugs.md) and [`references/slop.md`](references/slop.md), then launch both read-only reviewers in parallel with fresh contexts and no subagent spawning.

Pass each reviewer the repository path, base SHA, exact diff command, untracked files in scope, intent, out-of-scope, check results, and the full text of its axis reference.

Keep scoped files untouched while reviews run and wait without polling. A timeout, error, or empty reply is never a pass: cancel, verify stopped, and restart with the current tracking log.

### 3. Verify findings and apply minimal fixes

Verify every finding and re-judge its severity yourself before editing. For bugs, trace the failure from a real caller or supported use case. Another code path, rare edge case, minor perf cost, or a bare "add a test" request that fails the repo's testing bar is `minor` regardless of its incoming label.

- **Agree**: accept only verified `critical` or `major` findings within scope. If the fix requires a change to the data model, API, or state ownership, consult the `architecture` skill. Apply the smallest root-cause fix. Prefer deleting, narrowing, or encoding constraints in types or API shape over adding symptom guards, locks, caches, options, or prose alibis. Prove behavioral fixes with a repro, throwaway test, or runtime check; commit a permanent test only when it clears the repo's testing bar, and delete throwaway repro tests afterward.
- **Reject**: record concrete evidence (`file:line`, test, or command output). Treat `rejected` findings as closed unless new evidence overturns your decision. Never agree just to end the loop.
- **Decline**: if a valid finding is out of scope or `minor`, log it as a follow-up with a one-line reason.
- **Unverified external claims**: leave external-rule comments flagged by `slop` intact unless disproved from docs or source, and carry them into the final report for human confirmation.

Update both axis logs, re-run covering checks, and check `git diff --shortstat <base>`; if review edits bloated the diff, trim first. Commit the round's verified fixes once checks pass so each round has a clean checkpoint and delta (keep edits in the working tree only when reviewing uncommitted-only changes or asked not to commit).

### 4. Re-run only what changed

If budget remains, re-run each axis that still qualifies.

- Re-run `bugs` when an open `critical` or `major` `B*` remains or behavior code changed since its last review. Pure comment, doc, or format edits and test deletions need no `bugs` re-run.
- Re-run `slop` when an open `critical` or `major` `S*` remains or code, comments, suppressions, tests, or agent prose were added or rewritten since its last review. Simple deletions of flagged comments, dead prose, or redundant tests need no `slop` re-run.

For each qualifying axis, launch a fresh reviewer carrying the Step 2 inputs with current check results, its updated tracking log (`fixed`, `rejected`, `declined` with evidence), the base diff, and the delta since its last review annotated with the finding IDs that motivated each edit, following the Round 2+ rule in its axis reference. If a `B*` and `S*` conflict, the verified bug fix wins and its shape is negotiated with `slop`. Return to Step 3 when results arrive.

### 5. Stop and report

- **Clean**: neither axis qualifies for another round, zero `critical` or `major` findings remain open, checks match or beat the Step 1 baseline, and you have no unresolved material concerns.
- **Escalate**: you cannot resolve a material concern with the available evidence, or the budget runs out while another review is required. Summarize the evidence and what remains unresolved for the user to decide.

Run `git push` only after a `Clean` stop and only when the user asked to push, ship, or update a PR.

Report rounds run, diff size before and after, axis-separated outcomes (`Bugs` and `Slop`: fixed, rejected, declined follow-ups with reasons, and any unverified external claims), and push status.
