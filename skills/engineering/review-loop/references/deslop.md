# Deslop

Edit only the scoped diff and directly attached comments. Preserve behavior except for clear bugs.

## Code

Delete or narrow unnecessary code, including low-value tests, before adding locks, caches, helpers or options. Remove redundant guards and catches on trusted paths. Fix errors masked by `any`. Flatten nesting with early returns and follow local conventions.

## Comments and suppressions

Preserve compilation and execution directives except lint or type suppressions. Delete other comments and suppressions unless you can justify one of these exceptions.

- Legal or license headers.
- Non-obvious behavior forced by an external system or protocol beyond our control.
- Formatter ignores or suppressions for faulty or style-only lint rules.
- Public API contract docs.
- Issue or RFC links explaining constraints code can't express.

Trace warnings and workarounds to the symbols or calls they describe. Verify external claims against documentation or source. Delete unverifiable comments and report the uncertainty.

Inspect each suppressed rule. Fix correctness or safety violations before removing suppressions. Clarify internal behavior through names, narrower types or one supported API. Fix workaround causes minimally within scope.

Enforce local constraints with the simplest type, runtime check, test or lint rule. Remove warnings even for unenforced constraints and report the risk.

Summarize edits or report none. Count comments and suppressions removed, justify each exception and list unresolved issues.
