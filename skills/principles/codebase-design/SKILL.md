---
name: codebase-design
description: Design code that callers can use correctly with little context. Use when choosing data models, defining APIs or module boundaries, assigning state ownership, simplifying control flow or rethinking recurring workarounds.
---

# Codebase design

Assume the next agent will copy the nearest example. Trace what happens in each affected system when the agent does. If the example works only because its author knew an unwritten rule, make the interface enforce that rule.

## Decide what callers need to know

Give callers one supported way to perform each operation. Hide the internals that would let them bypass it. If callers must repeat a decision or follow a specific sequence, move that responsibility into the module that owns the operation.

Before writing code, sketch two distinct designs. Compare their types, signatures and module boundaries. Prefer the design where each piece of state has one owner and callers need fewer facts to use the API correctly.

## Simplify existing code

Follow the conventions of nearby code that handles similar cases. Keep cleanup focused and preserve behavior unless you find a clear bug.

Inline wrappers that only forward calls. Keep a wrapper when it enforces a rule every caller would otherwise have to remember. When nested branches obscure the main path, return early for cases that need no further work.

## Represent valid states

Choose a data structure that fits the most frequent reads and writes. Keep a simple local condition when a new structure would leave the same branches and invalid states in place.

- If several flags must change together, model the allowed states and transitions. Have the compiler flag unhandled states where possible.
- If several files repeat the same decision for each key, consider a shared lookup table.
- If callers could swap two arguments of the same type, give each a distinct domain type.

Derive types from the authoritative schema when one exists. If a cast only silences a type error, narrow the value or fix the mismatch at its source.

At a system boundary, parse external input into domain values and handle invalid input there. Validate values when you construct them. Inside the boundary, remove redundant guards and catch blocks for failures those checks already rule out. Keep business rules in pure functions over domain values.

## Decide which writes must be shared

Keep mutable state close to its owner. Derive other values from that state so callers never need to synchronize copies.

Two workers can overwrite each other's updates even if they change different keys in a JSON file. If the updates are independent, give each worker its own file and combine the results on read. If both workers must update the same record, coordinate writes through a single writer, a lock or compare-and-swap.

For operations that can retry, consider a crash after each side effect. The next attempt must be able to identify completed work, partial records and stale locks. Read the current state and apply only the remaining changes.

## Replace a recurring workaround

Trace the state that triggered the workaround. If the state is valid, fix the operation that failed to handle it. If the state is invalid, fix the first place that allowed it.

Sketch the design you would have chosen if you had known the requirement from the start. Remove redundant paths and obsolete examples first. Make the smallest change that resolves the cause.

Before retiring an API, check stored data, wire formats and consumers in other languages. If all callers can move together and no external consumer needs compatibility, migrate the callers and remove the old API in the same change.
