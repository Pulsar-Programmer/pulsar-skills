---
name: pulsar-review
description: Run a test server for every open PR, walk the user through what to check one PR at a time, and start a merge thread each time they approve. Use when asked to audit, test, or go through the open PRs.
---

# Pulsar Review

Never merge a PR without the user's OK for that PR.

1. List the repo's open PRs. For each, read its description, diff, checks, mergeability, commits behind the base branch, and whether it builds on another PR.
2. Give each PR its own linked worktree at its latest commit, leaving existing checkouts untouched. Install real dependencies there, since some dev servers reject a symlinked `node_modules`. Ask before running code from an outside contributor.
3. Start every dev server on a predictable free port (such as `3000 + PR number`). Load each key page and confirm it works before sharing its link. Fix setup failures; report failures caused by the PR.
4. Show one table in recommended review order: PR, checks, commits behind, server link, and pages to check. Put a base PR before any PR built on it.
5. Present only the first PR: its link, the exact pages to open, what changed, what to look at (themes, mobile, and edge cases where relevant), and any caveats. Then wait. If the user asks for a different PR, show that one.
6. On "OK merge" or similar, start a new T3 thread (`t3_thread_launch`) to merge the PR just presented. Give it the PR URL and the reviewed commit SHA. Tell it to update the branch if needed, wait for checks, merge, and verify, but stop and report if there are conflicts, failing checks, or new commits the user has not reviewed. Link the thread and present the next PR without waiting. Hold a PR built on another until its base has merged.
7. If the user skips a PR, move on. If they request changes, make them on that PR's branch, push, and show it again.
8. On "update" or "sync", and before presenting each PR, fetch and refresh the PR list. Fast-forward local `main` only if its checkout is clean, move the review worktrees to the latest PR commits, add servers for new PRs, and restart any that stopped. Report what merged, what changed, and what remains.
9. When no PRs remain or the user stops, stop the servers you started, remove the clean worktrees you created, and list each PR as merged, merging, skipped, or open.
