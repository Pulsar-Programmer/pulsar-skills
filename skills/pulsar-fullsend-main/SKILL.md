---
name: pulsar-fullsend-main
description: Commit the current work, merge it into local main, then delete the current worktree and branch. Use when asked to fullsend or commit, merge to main, and clean up.
---

# Pulsar Fullsend Main

Invocation authorizes the commit, local merge, and cleanup without another confirmation.

1. Identify the current branch, worktree, and main checkout. Preserve unrelated changes; stop if the intended changes are ambiguous.
2. Run relevant project checks, follow them to completion, and commit the intended changes once they pass. If a check or commit fails, inspect the error output, fix the cause within scope, rerun the relevant checks, and retry the commit. Continue until the checks pass and the commit succeeds or you can identify a specific blocker you cannot safely resolve. Never bypass a failing check.
3. Merge the branch into local `main` while preserving existing uncommitted changes. If the merge fails, inspect the error, resolve recoverable issues, rerun relevant checks for any fixes, and retry or complete the merge. Reconcile overlapping changes or merge conflicts only after confirming that no other agent is editing the affected files while you do so. Stop if that cannot be confirmed or another specific blocker prevents a safe merge. Never force or discard work.
4. Verify main contains the commit. From a surviving checkout, remove the clean task worktree if it is a linked worktree, then delete the merged branch with `git branch -d`. Never delete the primary checkout or `main`.
5. Settle the current thread with `t3_thread_organize`, then report the commit and cleanup. Push or delete remote branches only when requested.
