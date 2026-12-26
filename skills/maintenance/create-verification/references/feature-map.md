# Feature map

## Write the index

In `features/README.md`, link to Launch and list the shared prerequisites, seed data, health check and reset steps. Describe the controls available to the agent. Link each feature name to its file and summarize the behavior it covers.

Start each feature check from the shared baseline unless its prerequisites specify a different state. If a check changes data, capture the result and restore the baseline before the next check. Keep the evidence through each reset.

Define what counts as evidence for each interface. Label every capture with the feature ID and entry point. A successful attempt through one entry point leaves the others unverified.

- For a UI, capture the action and result with an accessibility snapshot and a screenshot that identifies the app.
- For a CLI, record the exact command, standard output, standard error and exit code.
- After a write, read the stored value through a second view. For example, reopen a saved note from the list and compare its title and body with the submitted values. A success message alone cannot prove persistence.

## Write one file per feature

Start with the feature name as the title and a short description of what users can do. Use these four second-level headings in order.

1. **Sub-features** gives each behavior a short ID and one line.
2. **How to get to it (user POV)** lists every user entry point, including shortcuts and alternate interfaces.
3. **Driving it with `<harness>`** names the actual tool in the heading. Start with `Preconditions:`. For each entry point, pair the user action with an exact command and an observable result.
4. **Gotchas** records missing prerequisites, misleading success signals and reset steps specific to the feature. If seed data is missing, report the failed path and preserve its expected result.

For asynchronous actions, wait for a visible result or a completed empty state. A blank list while search is running says nothing about whether the query matched.

## Example feature file

This example assumes a disposable Git repository with `build/` in `.gitignore` and no tracked files.

```markdown
# Check ignored paths

Find out whether Git ignores a path passed as an argument or on standard input.

## Sub-features

- `ignored-match` prints an ignored path.
- `ignored-miss` leaves standard output empty for a path outside the ignore rules.

## How to get to it (user POV)

Pass a path to `git check-ignore` or pipe a list of paths to `git check-ignore --stdin`.

## Driving it with Git

Preconditions: Start in the repository root. Only the build directory matches an ignore rule.

- **Check a match.** `git check-ignore build/log.txt` prints `build/log.txt` and exits with code 0.
- **Check a miss.** `git check-ignore src/main.txt` prints nothing and exits with code 1.
- **Check both paths.** `printf '%s\n' build/log.txt src/main.txt | git check-ignore --stdin` prints only `build/log.txt` and exits with code 0.

## Gotchas

Git skips tracked paths by default. Exit code 1 means no path matched. A mixed list can succeed even when only one path matches.
```
