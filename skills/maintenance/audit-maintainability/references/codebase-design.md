# Codebase design

## Follow a change

For a repository-wide audit, start where recent commits cluster. Widen the search if changes are scattered.

Read the relevant glossary and design decisions. Trace a real change from callers through the implementation.

- Where must you visit several modules to understand one concept?
- Which callers must know the same ordering constraints, error handling rules or state transitions?
- Which decisions require coordinated edits across modules, tests and documentation? Trace the work even when every edit was correct.
- Which changes to a module's internals force edits in its callers?
- Which behaviors are hard to test through the interface callers use? What private details do tests depend on, and why?

Imagine deleting a module. If the complexity disappears, the module may just forward calls. If callers have to recreate its behavior, identify what the module hides from them.

## Trace workarounds

Look for a common cause behind reverts, review corrections and workarounds. Cite at least two incidents before calling a mistake recurring. Show how it can still happen.

Trace guards, catches, unsafe casts and nested branches to the inputs that reach them. Check what callers already guarantee. When code breaks a local convention, identify the requirement it serves or the problem it causes.

Look for competing owners of the same state, lists kept in sync by hand and obsolete examples that callers still follow.
