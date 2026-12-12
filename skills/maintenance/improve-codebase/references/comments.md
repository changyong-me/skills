# Comments and suppressions

## Check the claim

Recommend deleting a comment unless you can show that one of five exceptions applies:

- Legal or license headers.
- Non-obvious behavior forced by an external dependency, platform, vendor, or protocol we can't change.
- Formatter ignores or suppressions for faulty or style-only lint rules.
- Doc comments defining a public API contract.
- Issue or RFC links explaining a constraint the code can't express.

Flag narration, banners, and commented-out code. When a comment says `IMPORTANT`, `do not remove`, or explains a workaround, trace the symbol or call it refers to. Check external claims against the relevant docs or source and confirm they still apply to a live code path. If you're still unsure, recommend deletion and say what you couldn't verify.

Look up the rule behind each lint or type suppression. If it protects correctness or safety, identify the code that violates it and show how to fix it so the suppression can go.

When a comment explains surprising behavior in our own code, name the symbol that needs to change. A clearer name, a narrower type, or a single supported API may make the explanation unnecessary.

## Fix the cause

Remove comments unless the evidence supports an exception. If a suppression hides a real problem, fix the code and remove the suppression. Trace each workaround to its cause and eliminate it with the smallest change in scope. If the cause lies outside the scope, report what's left instead of adding another guard.

For a constraint we control, use the simplest type, runtime check, test, or lint rule that enforces it. If you decide against enforcing it, still remove the warning and report the constraint and what can go wrong.
