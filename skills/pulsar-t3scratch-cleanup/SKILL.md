---
name: pulsar-t3scratch-cleanup
description: Remove the current project's linked worktree, or clean up and settle the current T3 scratch thread.
---

Check the current workspace before cleanup. If it is a project checkout, use `git worktree list --porcelain` to verify that the current checkout is a linked worktree. If it is the primary checkout or you cannot verify its identity, stop. From a surviving checkout of the same repository, run `git worktree remove -- <path>` after verifying that any work to keep is saved outside the worktree. If Git refuses removal, report why and stop. For a project checkout, report the result and end there.

For a scratch workspace, verify that it is this thread's folder directly inside `~/.t3/scratch/`. Stop background processes started there and delete unnecessary space-heavy files such as dependencies, caches, cloned repos, temp logs, and downloaded media. Preserve final deliverables the user wants to keep. If none are needed, clear the folder's remaining contents.

Report what was removed and the disk space freed, then settle the scratch thread with `t3_thread_organize` and `action: "settle"`.
