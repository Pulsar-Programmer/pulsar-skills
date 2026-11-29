---
name: pulsar-t3scratch-cleanup
description: Clean up unnecessary space-heavy files in the current thread's T3 scratch directory, remove its linked Git worktree, and settle the thread.
---

Run at the end of a scratch thread. Confirm the current workspace is a single thread folder directly inside `~/.t3/scratch/` (never `~/.t3/scratch/` itself or another thread's folder).

If this thread has a linked Git worktree, identify its path with `git worktree list --porcelain` before deleting scratch files.

Stop any background processes started in this thread's folder, then delete only unnecessary space-heavy files inside this thread's folder (dependencies like `node_modules` or `.venv`, build caches, cloned repos, temp logs, and downloaded media). Preserve any final deliverables the user wants to keep, or clear the remaining contents of this thread's folder if none are needed. Skip the linked worktree during this step.

From a surviving checkout of the same repository, remove the thread's worktree with `git worktree remove <path>` only after verifying any work to keep is saved outside it. If Git refuses removal, report why and leave the worktree in place.

Report what was removed and the disk space freed, then settle this thread (`t3_thread_organize` with `action: "settle"`).
