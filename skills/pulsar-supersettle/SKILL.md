---
name: pulsar-supersettle
description: Clean up a T3 thread's linked worktree or `~/.t3/scratch/` workspace and settle the thread—committing and pushing unintegrated git work to its own branch off main without merging into main, removing unused/integrated worktrees, or clearing scratch files.
---

# Pulsar Supersettle

Clean up after this thread and settle it, without losing any work. This is dangerous, so be certain what you are deleting belongs to this thread and is safe to delete. If you can't tell, or something fails, stop and say so.

Never merge into `main`; that is what `pulsar-fullsend-main` is for. Never delete the project itself or its primary checkout.

**If the thread has a worktree:**

- **Its changes are already in `main` on the remote:** delete the worktree and the local branch.
- **They aren't, or some are uncommitted:** commit everything to the thread's own branch off `main`, making a new one if it doesn't have one. Push the branch and confirm the remote has all of it, then delete only the worktree. Keep the branch.

**If the thread has a scratch folder in `~/.t3/scratch/`:** delete everything inside that thread's folder that takes up space and isn't necessary, and stop anything still running from it. Keep finished files the user asked for. Never touch other threads' scratch folders.

Then settle the thread. Report the branch you pushed, what you removed, and the space freed.
