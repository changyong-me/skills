# Deslop

Edit files directly. Limit edits to the scoped diff and comments directly attached to the changed code. Preserve behavior unless you find a clear bug.

Summarize what you changed, how many comments and suppressions you removed, and anything you couldn't resolve. If there's nothing to clean up, say so.

## Unnecessary code

Delete, trim, or consolidate code the change doesn't need, including redundant or low-value tests. Prefer deleting or narrowing code over adding a lock, cache, helper, or option.

Remove unnecessary guards and `try/catch` blocks on trusted paths. Fix type errors hidden by casts to `any`. Use early returns to simplify deep nesting and follow local conventions.

## Comments and suppressions

Preserve directives that affect compilation or execution unless they suppress lint or type checks. Delete all other comments and suppressions in scope unless an exception applies.

### What to keep

For each one you keep, show which of the five exceptions applies and why.

- Legal or license headers.
- Non-obvious behavior forced by an external dependency, platform, vendor, or protocol we can't change.
- Formatter ignores or suppressions for faulty or style-only lint rules.
- Doc comments defining a public API contract.
- Issue or RFC links explaining a constraint the code can't express.

### Verify the claim

Delete narration, banners, and commented-out code. When a comment says `IMPORTANT`, `do not remove`, or explains a workaround, trace the symbol or call it refers to. Check external claims against the relevant docs or source and confirm they still apply to a live code path. If you're still unsure, delete the comment and say what you couldn't verify.

### Fix the cause

Look up the rule behind each lint or type suppression. If it protects correctness or safety, fix the violation before removing the suppression.

When a comment explains surprising behavior in our own code, make the behavior clear with a better name, a narrower type, or a single supported API.

Trace each workaround to its cause. Apply the smallest fix in scope and report what remains outside it.

For constraints we control, use the simplest type, runtime check, test, or lint rule that enforces them. If a constraint stays unenforced, still remove the warning and explain what can go wrong.
