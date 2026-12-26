# Babysit a PR

## Watch the PR

Watch one PR at a time until it's ready to merge or needs the owner's attention. Never rebase, retarget or force-push while babysitting. Run [`python3 scripts/watch-pr.py <pr-url>`](../scripts/watch-pr.py) from the skill directory with an authenticated GitHub CLI.

## Handle blockers

1. **Conflicts and stale branches.** On a conflict or a `BEHIND` merge state, stop and name the branch that needs a rebase. Ask the owner to check the base for new callers of moved or deleted code.
2. **Review threads.** Report unresolved threads with links and stop. Leave replies, fixes and resolution to the owner.
3. **CI.** Give a flaky check one fresh run. Commit a fix only for a failure caused by this diff. Run the watcher again after a retry or fix.

## Stop watching

If the PR was merged or closed, report the outcome and stop. If the user needs to make a decision, stop and explain the choice. If the watcher times out or fails, stop and report the error.

If `reviewDecision` is `REVIEW_REQUIRED`, wait for approval even when the watcher returns `READY`. Babysitting never authorizes a merge.
