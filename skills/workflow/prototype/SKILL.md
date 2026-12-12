---
name: prototype
description: Build a throwaway prototype to settle a design question.
disable-model-invocation: true
---

# Prototype

Start with the decision you need to make. How much information should fit on one screen? Which interaction feels right? Does one approach respond faster than another? If there's no decision to make, skip the prototype.

If the visual direction is still open, look for examples and put together a mood board of themes, color palettes, and layouts. Let the user pick which directions to explore before you build.

## Build the prototype

Work in a scratch directory outside the production source tree. You're going to throw this code away, so skip planning, tests, and abstractions. Try ideas the user hasn't suggested, and be ready to abandon an approach and try another.

For a visual question, use plain HTML, CSS, and JavaScript or the lightest tools that can show the idea. Skip the production framework. You can load dependencies from a CDN and use a dev server with hot reload.

For a question about behavior or timing, write the smallest script that lets you observe it.

When comparing alternatives, give each one a name and let the user switch between them with buttons or a keypress.

## Show what you learned

What you observe is the test. Try the interaction yourself and take a screenshot of each visual variant. For a question about behavior or timing, show what happened by printing the output, logging the elapsed time, or watching the result render.

Show the alternatives you tried and the evidence you gathered. Explain the tradeoffs and recommend an approach. Give the user the path to the scratch directory and make clear that the prototype is disposable.

Hand off the chosen direction for implementation. Use the `architecture` skill if the next decision is how to structure the code.
