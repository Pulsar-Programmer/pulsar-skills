---
name: pulsar-supersettle
description: Clean up a T3 thread's linked worktree or `~/.t3/scratch/` workspace and settle the thread—committing and pushing unintegrated git work to its own branch off main without merging into main, removing unused/integrated worktrees, or clearing scratch files.
---

# Pulsar Supersettle

Never merge into `main` (use `pulsar-fullsend-main` for that) and never discard unintegrated work or requested deliverables. Stop on any failed check or git error.

1. Identify the thread (`t3_worktree_status` or `t3_thread_read` + `t3_worktree_list`), workspace path, and branch (if any), and branch on workspace type:

## Scratch workspace (`~/.t3/scratch/`)

1. Verify the workspace is this thread's folder directly inside `~/.t3/scratch/` (if not, stop).
2. Stop background processes started there and delete unnecessary space-heavy files (dependencies, caches, cloned repos, temp logs, downloaded media).
3. Preserve final deliverables the user wants to keep; if none are needed, clear the folder's remaining contents.
4. Settle the thread (`t3_thread_organize`, `action: "settle"`), and report what was removed and the disk space freed.

## Linked git worktree

1. Verify via `git worktree list --porcelain` that `<path>` is a linked worktree (if it is the primary checkout or cannot be verified, stop).
2. Fetch `origin` and check `git -C <worktree> status --porcelain` and whether `<branch>` has commits not in `origin/main` (`git cherry origin/main <branch>` or `git merge-base --is-ancestor <branch> origin/main`).
3. **If clean and already integrated into `origin/main` (no uncommitted changes and no unmerged commits):** from a surviving checkout, run `git worktree remove -- <path>` and `git branch -d <branch>` (`-D` only if `git cherry` or a merged PR proved all commits are in `origin/main`).
4. **If unintegrated or dirty:**
   - Ensure `<worktree>` is on a dedicated feature branch off `main` (reuse the existing non-`main`/`master` branch; only run `git checkout -b <branch>` if detached or on `main`/`master`).
   - If dirty, stage and commit (`git -C <worktree> add -A && git -C <worktree> commit -m "<msg>"`).
   - Always push `<branch>` to `origin` (`git -C <worktree> push -u origin <branch>`) and verify `origin/<branch>` matches `<branch>` (`git -C <worktree> rev-parse <branch> origin/<branch>`) before removing the worktree or settling.
   - From a surviving checkout, run `git worktree remove -- <path>`, keeping `<branch>` intact locally and on `origin`.
5. Settle the thread (`t3_thread_organize`, `action: "settle"`), and report the pushed remote branch (`origin/<branch>`) and cleanup result.
