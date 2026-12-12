---
name: architecture
description: Use when designing data models, APIs, or module boundaries, deciding who owns state, or rethinking recurring workarounds.
---

# Architecture

A good design gives each piece of state a single owner. Callers have one obvious way to perform a task and need to know very little about how it works.

When a change crosses a function boundary or shifts ownership of state, trace the affected systems and sketch two different designs. Compare their types, signatures, and module boundaries from the caller's perspective. If several callers have to make the same decision, let the module make it once and give them the result.

## Modeling the domain

How will the code read and write the data? Choose a data structure that fits the most common operations before writing the logic. If you're adding a second flag that has to stay in sync with the first, consider a state machine.

Use the simplest type that supports the operations you need. An ordinary list is enough if all you do is iterate over it. A function that needs the first item can take a nonempty list. Check once at the boundary and carry that guarantee in the type.

When a field only makes sense in one state, put it on that variant. A discriminated union lets the compiler flag cases you've missed. If two arguments share a primitive type but mean different things, give them distinct types so the compiler can catch a mix-up.

## Parse at the boundary

The point of parsing is that the rest of the code can trust the result. Where data enters the system, handle input errors and turn raw values into domain types. Validate each value when you construct it. If a schema already defines the input, derive the input type from it.

Keep transport and framework types out of the domain's public interface. Express the business logic as pure functions over domain values.

## Who owns the state?

The wider the scope of a mutable value, the more code you have to read to find out where it comes from and what can change it. Keep it local to the code that needs it. If you can derive a value from its source, there's one less copy to keep in sync.

Before coordinating two writers, ask whether they need to share a write target. Two workers that each read, edit, and replace the same JSON file can overwrite each other's changes even if they update different keys. If their results are independent, give each worker its own file and combine the results when reading.

When an invariant requires a shared target, coordinate writes through a single writer, a lock, or a compare-and-swap operation.

## Retries and partial failures

An **idempotent operation** leaves the system in the same state whether you run it once or several times. To make retries safe after a crash, compare the current state with the desired state and apply only the difference.

Imagine a crash after each side effect. How will the next attempt recognize a stale lock, a temporary file, or a partially written record? For file updates, write to a temporary path and rename the finished file into place.

## When to change the design

If a rule is clear, local, and unlikely to grow, keep the code simple. Before adding a layer, ask which branches it removes or which invalid states it rules out. Inline wrappers that only forward arguments.

Design for observed usage. Add guards, validators, and parsers only when the requirements or actual inputs call for them.

A guard that keeps cropping up is worth tracing. Can the state it handles legitimately occur? If so, handle it where the code failed. If it violates an invariant, fix the first place that allowed it.

Ask how you'd design the affected code if the requirement had been there from the start. Choose the smallest change that addresses the cause within scope.

When refactoring an internal API, migrate its callers and remove the old API in the same change only if all callers can move together and no external users depend on the old contract.

Update tests to cover the new contract. Remove tests that only enforce details of the old implementation.
