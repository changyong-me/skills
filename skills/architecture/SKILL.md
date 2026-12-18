---
name: architecture
description: Software architecture from the caller's perspective. Use when designing data models, APIs, or module boundaries, deciding who owns state, or rethinking recurring workarounds.
---

# Architecture

When a change crosses a function boundary or shifts state ownership, trace its impact and sketch two designs. Compare types, signatures and module boundaries from the caller's perspective. Offer one obvious path per task. Move repeated decisions into the owning module.

## Model the domain

Choose structures for common reads and writes. Use the simplest type that guarantees what callers need. A list suffices for iteration. If the first item must exist, check once at the boundary and pass a nonempty list.

- Consider a state machine for interdependent flags.
- Put state-specific fields on the corresponding discriminated union variant.
- Give easily swapped arguments distinct types.

Parse raw input at the boundary, handle errors there and validate domain values at construction. Derive input types from schemas. Keep business logic pure and transport and framework types out of domain interfaces.

## State and retries

Give each piece of state one owner. Keep mutable state local and derive values where possible.

Separate independent writes before adding synchronization. Workers replacing one JSON file can lose updates even to different keys. Give each a file and combine on read. If an invariant requires shared writes, use a single writer, lock or compare-and-swap.

Make retries idempotent by applying only the difference from the desired state. Assume a crash after each side effect and trace how retries detect stale locks, temporary files or partial records. Write files to temporary paths and rename into place.

## Change the design

Keep simple, stable rules local. Justify new layers by branches or invalid states they eliminate. Inline forwarding wrappers.

Add guards, validators or parsers only for requirements or observed inputs. Trace recurring guards. Handle valid states where they fail. Fix broken invariants where first violated.

Consider the design you'd have chosen knowing the requirement upfront. Make the smallest root-cause fix in scope.

Migrate callers and delete an old API together only if all callers can move and no external users depend on it. Test the new contract and drop tests tied solely to old internals.
