---
name: pulsar-fullsend-main
description: Commit the current work, merge it into local main, then delete the current worktree and branch. Use when asked to fullsend or commit, merge to main, and clean up.
---

# Pulsar Fullsend Main

Invocation authorizes the commit, local merge, and cleanup without another confirmation.

1. Identify the current branch, worktree, and main checkout. Preserve unrelated changes; stop if the intended changes are ambiguous.
2. Run relevant project checks, follow them to completion, and commit the intended changes once they pass. If a check or commit fails, inspect the error output, fix the cause within scope, rerun the relevant checks, and retry the commit. Continue until the checks pass and the commit succeeds or you can identify a specific blocker you cannot safely resolve. Never bypass a failing check.
3. Merge the branch into local `main` while preserving existing uncommitted changes. If the branch was cut from history `main` no longer has (for example, before `main` was rebuilt), and a merge would bring in unrelated old commits, cherry-pick only the task's commits onto `main` instead, rerun the relevant checks there, and fast-forward `main`. If the merge or cherry-pick fails, inspect the error, resolve recoverable issues, rerun relevant checks for any fixes, and retry or complete it. Reconcile overlapping changes or conflicts only after confirming that no other agent is editing the affected files while you do so. Stop if that cannot be confirmed or another specific blocker prevents a safe merge. Never force or discard work.
4. Verify main contains the change: `git cherry main <branch>` marks every task commit `-`. From a surviving checkout, remove the clean task worktree if it is a linked worktree, then delete the branch: `git branch -d`, or `git branch -D` when its commits were cherry-picked. Deleting the branch is part of this invocation; do not ask first. Never delete the primary checkout or `main`.
5. Report the commit and cleanup. Push or delete remote branches only when requested.
