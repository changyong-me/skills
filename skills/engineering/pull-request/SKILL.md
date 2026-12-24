---
name: pull-request
description: Write and monitor pull requests. Use when drafting, opening, updating or monitoring a pull request.
---

# Pull request

Follow the [writing guide](references/writing.md) for titles and descriptions.

## Open or update

Reuse an open PR matching the head repository, branch and base. Preserve author edits and draft status unless asked otherwise.

Review the diff against the base for omissions and unrelated changes. Use the published diff for title or description edits alone. Check text and attachments for sensitive data before publishing. Return the link unless asked to monitor.

## CI and reviews

If merged, closed or superseded, report and stop. Close only on request.

Separate regressions from flaky or pre-existing CI failures. Verify findings against current code, including those in older unresolved threads. Explain rejections. Resolve threads only with permission.

Fix regressions and material issues within scope. Use `architecture` for changes to data models, APIs, module boundaries or state ownership. Stop for approval if review fixes substantially expand the diff.

Verify fixes before pushing, using `verify-<app>` where applicable. Recheck CI and reviews after each push.

## Wait for changes

Use one watcher per PR. Stay quiet between changes and stop watching at handoff.

Without a watcher, run [`scripts/pr-wait.py <pr-url>`](scripts/pr-wait.py) from the skill directory before inspection. It needs Python 3 and an authenticated GitHub CLI. To wait, pass the last token with `--since <token>`. Recheck the PR even if the token is unchanged.

## Readiness

Fetch the base. If the branch is behind, has conflicts or new base commits touched PR files, update it per repo conventions. Review the updated diff and rerun affected checks.

After CI and automated reviews, report readiness or blockers. Stop and explain any required human action.
