---
name: pull-request
description: Write and monitor pull requests. Use when drafting, opening, updating or monitoring a pull request.
---

# Pull request

Use the [writing guide](references/writing.md) for PR titles and descriptions. After opening or updating a PR, return the link unless asked to monitor CI and reviews.

## Open or update

Reuse an open PR with the same head repository, head branch and base branch. Preserve author edits and draft status unless asked otherwise.

Review the diff against the base for missing or unrelated changes. When editing only the title or description, use the published diff.

Check the title, description and attachments for sensitive data before publishing.

## CI and reviews

If the PR is merged, closed or superseded, report its status and stop. Close a PR only on request.

Distinguish regressions from flaky or pre-existing CI failures. Check review findings against the current code, including findings in older unresolved threads.

If you reject a finding, explain why. Resolve threads only with permission.

Fix regressions and other material issues within scope. Use `architecture` for changes to data models, APIs, module boundaries or state ownership. If review fixes substantially expand the diff, stop and ask for approval.

Verify each fix before pushing, using the project's `verify-<app>` skill where applicable. Recheck CI and reviews after each push.

## Wait for changes

While CI or automated reviews are pending, use one watcher per PR. Stay quiet between meaningful changes and stop watching at handoff.

If no watcher is available, run [`scripts/pr-wait.py <pr-url>`](scripts/pr-wait.py) from the skill directory before inspecting the PR. It requires Python 3 and an authenticated GitHub CLI.

To wait for changes, rerun the script with `--since <token>` using the last token it printed. Recheck the PR even if the token is unchanged.

## Readiness

Fetch the base branch. If the PR branch is behind, conflicts with the base or touches the same files as new base commits, update it according to repository conventions. Review the updated diff and rerun affected checks.

Once CI and automated reviews finish, report whether the PR is ready or what still blocks it. If you need human input, stop and explain why.
