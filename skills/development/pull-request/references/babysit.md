# Babysit a PR or stack

## Start watching

With the GitHub CLI authenticated, run [`python3 scripts/watch-pr.py -R OWNER/REPO 42`](../scripts/watch-pr.py) from the skill directory. Replace `OWNER/REPO` and `42` with the repository and PR number.

For a stack, list every open PR number in dependency order, starting with the lowest PR. If another PR joins the stack, restart with the updated list.

## Handle blockers

Never rebase, retarget or force-push while babysitting. If any PR has a conflict or is `BEHIND`, stop before investigating CI. Name the branch that needs a rebase and ask the owner to check the base for new callers of moved or deleted code.

Inspect failing checks with `gh pr checks 42 -R OWNER/REPO`. Give a flaky check one fresh run. Commit a fix only for a failure caused by this diff. Restart the watcher after a retry or fix.

## Stop watching

If a PR was closed without merging, report it and stop. If the user needs to make a decision, stop and explain the choice. Report any monitoring failure or timeout.

Wait for required approvals. When one PR merges, keep watching the rest. Report which PRs merged and which are ready to merge. Babysitting never authorizes a merge.
