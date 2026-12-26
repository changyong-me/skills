---
name: prototype
description: Build a throwaway prototype to settle a design question. Use when the user requests a prototype or a small experiment can resolve a choice between designs.
---

# Prototype

Name the decision the prototype needs to settle. Which layout makes the next action easier to find? Which approach renders the first result sooner?

If the visual direction is open, gather examples into a mood board of themes, colors and layouts. Let the user choose which directions to explore before you build.

## Run the experiment

Build only what you need to answer the question. Work in a scratch directory outside the production source tree. Skip planning, tests and abstractions. Try ideas beyond the user's suggestions and discard weak ones.

If the codebase has no precedent for a UI interaction or architectural decision, or if the choice depends on how the product feels to use, build two or three prototypes and compare them side by side.

- **Visuals.** Use plain HTML, CSS and JavaScript or the lightest tools that can show the idea. Skip the production framework. CDN dependencies and hot reload are fine.
- **Behavior or timing.** Write the smallest script that reproduces the behavior you want to observe.

When comparing alternatives, label each one and let the user switch between them with buttons or a keypress.

## Show what you learned

For a visual decision, try the interactions yourself and include a screenshot of each variant in your final response. For behavior or timing, run the script and show the output, elapsed time or rendered result.

Show the alternatives you tried. Use the evidence to explain the tradeoffs and recommend an approach. Share the scratch directory path and make clear that the prototype is disposable.
