---
name: pulsar-supersettle
description: Clean up a T3 thread's linked worktree and settle the thread—committing and pushing work to its own branch off main without merging into main, or removing an unused/already-integrated worktree.
---

# Pulsar Supersettle

Never merge into `main` (use `pulsar-fullsend-main` for that) and never discard unintegrated work. Stop on any failed check or git error.

1. Identify the thread (`t3_worktree_status` or `t3_thread_read` + `t3_worktree_list`), worktree path, and branch.
2. Verify via `git worktree list --porcelain` it's a linked worktree (not the primary checkout).
3. Check `git -C <worktree> status --porcelain` and whether `<branch>` has commits not in `main`/`origin/main` (`git cherry main <branch>` or `git merge-base --is-ancestor`).
4. **If clean and already integrated (no uncommitted changes and no unmerged commits):** from a surviving checkout, run `git worktree remove -- <path>` and `git branch -d <branch>` (`-D` only if `git cherry` or a merged PR proved all commits are in `main`).
5. **If unintegrated or dirty:**
   - Ensure `<worktree>` is on a dedicated feature branch off `main` (reuse the existing non-`main`/`master` branch; only run `git checkout -b <branch>` if detached or on `main`/`master`).
   - If dirty, stage and commit (`git add -A && git commit -m "<msg>"`).
   - Push to remote (`git push -u origin <branch>`).
   - From a surviving checkout, run `git worktree remove -- <path>`, keeping `<branch>` intact locally and on `origin`.
6. Settle the thread (`t3_thread_organize`, `action: "settle"`), and report the branch and cleanup result.
