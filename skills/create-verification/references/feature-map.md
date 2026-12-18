# Feature map

In `features/README.md`, link to Launch in `SKILL.md`, describe starting state and reset steps, then link each feature name to a kebab-case Markdown file with a short summary.

Specify evidence per feature and entry point exercised. For UIs, capture an accessibility snapshot and a screenshot identifying the app. For CLIs, record command, stdout, stderr and exit code.

## Feature files

Use the feature name and a short user-facing summary. Keep the four headings below in order, substituting the actual tool name for Git. Give each behavior an ID and one line. List every entry point, prerequisites, exact commands and observable results. Verify persistence through a second read-only view. Include missing prerequisites and misleading success signals in Gotchas.

```markdown
# Check ignored paths

See which paths Git ignores.

## Sub-features

- `ignored-match` prints matching paths.
- `ignored-miss` reports no match.

## How to get to it (user POV)

Pass paths as arguments or on standard input.

## Driving it with Git

Use the disposable repo from the index. Only `build/` is ignored.
Both paths must be untracked.

- `git check-ignore build/log.txt` prints `build/log.txt` and exits 0.
- `git check-ignore src/main.txt` prints nothing and exits 1.
- `printf 'build/log.txt\nsrc/main.txt\n' | git check-ignore --stdin`
  prints only `build/log.txt` and exits 0.

## Gotchas

Git skips tracked files by default. Exit 1 means no match.
```
