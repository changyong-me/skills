# Feature map

The feature map tells the next agent how to reach a feature and what a user can observe when it works.

## Write the index

In `features/README.md`, link to the Launch section of `SKILL.md` for startup instructions. Describe the starting state the features expect and how to restore it between attempts. Link each feature by name to a kebab-case Markdown file and summarize what it covers.

Specify what to capture for each interface. For a UI, save an accessibility snapshot and a screenshot that identifies the app. For a CLI, record the command, stdout, stderr, and exit code.

Record the feature and entry point with each piece of evidence. If the same action is available through a toolbar, a shortcut, and a CLI, report which paths you tried. A successful click tells you nothing about the shortcut.

## Write each feature file

Start with the feature name as the title and a short paragraph describing what the user can do. Use four second-level headings in this order.

- **Sub-features** gives each behavior a short identifier and a one-line description.
- **How to get to it (user POV)** lists every user entry point.
- **Driving it with `<harness>`** names the actual tool in the heading. Start with the prerequisites, then pair each action with the exact command and observable result. Check persistent changes through a second, read-only view.
- **Gotchas** explains what can invalidate a run, including missing prerequisites and misleading success signals.

## Example

For a CLI that accepts paths as arguments or on standard input, a feature file might look like this.

```markdown
# Check ignored paths

Git tells you which paths it ignores before you try to add them to a commit.

## Sub-features

- `ignored-match` prints paths that match an ignore rule.
- `ignored-miss` reports when none of the supplied paths match.

## How to get to it (user POV)

Pass paths to `git check-ignore` as arguments or pipe them to `git check-ignore --stdin`.

## Driving it with Git

Start in the disposable repository from the index. Its only ignore rule is
`build/` and neither path is tracked.

- Run `git check-ignore build/log.txt`. It prints `build/log.txt` and exits 0.
- Run `git check-ignore src/main.txt`. It prints nothing and exits 1.
- Run `printf 'build/log.txt\nsrc/main.txt\n' | git check-ignore --stdin`.
  It prints only `build/log.txt` and exits 0.

## Gotchas

Git skips tracked files by default. Exit 1 means no path matched.
```
