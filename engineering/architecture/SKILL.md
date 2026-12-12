---
name: architecture
description: Software architecture from the caller's perspective. Use when designing data models, APIs, or module boundaries, deciding who owns state, or rethinking recurring workarounds.
---

# Architecture

Give each piece of state a single owner. Callers should have one obvious way to perform a task and need little knowledge of the implementation.

When a change crosses a function boundary or shifts state ownership, trace the affected systems and sketch two different designs. Compare their types, signatures, and module boundaries from the caller's perspective. Move decisions shared by several callers into the module that owns them.

## Modeling the domain

Before implementing the logic, choose a data structure that fits the most common reads and writes. If two flags need to stay in sync, consider a state machine.

Use the simplest type that supports the required operations. An ordinary list suffices for iteration, but a function that needs the first item can take a nonempty list. Check once at the boundary and carry the guarantee in the type.

When a field belongs to just one state, put it on that variant of a discriminated union. The compiler can then flag missing cases. If two arguments share a primitive type but differ in meaning, give them distinct types to catch accidental swaps.

## Parse at the boundary

Parse raw input into domain types at the system boundary. Handle input errors there and validate values at construction so the rest of the code can trust them. Derive the input type from the schema when one exists.

Keep transport and framework types out of the domain's public interface. Express the business logic as pure functions over domain values.

## Who owns the state?

Keep mutable state local to the code that needs it so each writer is easy to identify. Derive values from their source whenever possible to avoid keeping copies in sync.

Check whether concurrent writers need a shared target before coordinating writes. Two workers that each read, edit, and replace the same JSON file can overwrite each other's changes even when updating different keys. For independent results, give each worker its own file and combine the results on read.

When an invariant requires a shared target, coordinate writes through a single writer, a lock, or a compare-and-swap operation.

## Retries and partial failures

An **idempotent operation** leaves the system in the same state whether you run it once or several times. To make retries safe after a crash, compare the current state with the desired state and apply only the difference.

Assume a crash after each side effect and trace how the next attempt detects a stale lock, temporary file, or partial record. For file updates, write to a temporary path and rename the finished file into place.

## When to change the design

Keep the implementation simple when a rule is clear, local, and unlikely to grow. Before adding a layer, identify the branches it removes or the invalid states it rules out. Inline wrappers that only forward arguments.

Add guards, validators, and parsers only when requirements or observed inputs call for them. When a guard recurs, trace the state it handles. If the state is valid, handle it at the point of failure. If it violates an invariant, fix the first place that allowed it.

Consider how the design would differ if the requirement had been clear from the start. Apply the smallest root-cause fix within scope.

When refactoring an internal API, migrate its callers and remove the old API in the same change only if all callers can move together and no external users depend on the old contract. Update tests to cover the new contract and remove those that only enforce details of the old implementation.
