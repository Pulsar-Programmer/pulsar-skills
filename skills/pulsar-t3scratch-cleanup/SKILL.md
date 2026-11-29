---
name: pulsar-t3scratch-cleanup
description: Clean up unnecessary space-heavy files in the current thread's T3 scratch directory at the end of a scratch thread and settle it.
---

Run at the end of a scratch thread. Confirm the current workspace is a single thread folder directly inside `~/.t3/scratch/` (never `~/.t3/scratch/` itself or another thread's folder).

Stop any background processes started in this thread's folder, then delete only unnecessary space-heavy files inside this thread's folder (dependencies like `node_modules` or `.venv`, build caches, cloned repos, temp logs, and downloaded media). Preserve any final deliverables the user wants to keep, or clear the remaining contents of this thread's folder if none are needed.

Report what was removed and the disk space freed, then settle this thread (`t3_thread_organize` with `action: "settle"`).
