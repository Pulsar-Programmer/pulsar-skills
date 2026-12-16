---
name: pulsar-supersettle
description: Delete a T3 thread's linked worktree and branch, then settle the thread, only after verifying all changes are integrated.
---

# Pulsar Supersettle

Destructive cleanup: never commit, merge, or discard unintegrated work. Stop on any failed check.

1. Identify the target thread (`t3_worktree_status` for the current thread, or `t3_thread_read` and `t3_worktree_list` for a given thread), its worktree path, and its branch.
2. Verify with `git worktree list --porcelain` that the path is a linked worktree—not the primary checkout—and the branch is not the default branch (`main`/`master`). Stop if it is primary, detached, or unverified.
3. Check `git -C <worktree> status --porcelain`. Stop if there are staged, unstaged, or untracked files.
4. Verify all branch commits are integrated into the target branch (e.g., `main` or `origin/main`): `git merge-base --is-ancestor <branch> <target>` succeeds, or `git cherry <target> <branch>` has no `+` lines (or a merged PR is confirmed for the exact head SHA). Stop if any commit is unintegrated; never force-remove or discard work.
5. From a surviving checkout (such as the primary checkout), run `git worktree remove -- <path>`, then `git branch -d <branch>` (use `-D` only when `git cherry` or a confirmed squash/rebase PR proved every commit is already in `<target>`).
6. Settle the thread with `t3_thread_organize` (`action: "settle"`, passing `threadId` if not the current thread).
7. Report the removed worktree, deleted branch, integration check, and settled thread.
