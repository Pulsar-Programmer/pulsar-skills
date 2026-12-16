---
name: pulsar-supersettle
description: Clean up a T3 thread's linked worktree and settle the thread—deleting the branch if integrated, or committing and pushing to a new branch if not.
---

# Pulsar Supersettle

Never discard unintegrated work. Stop on any failed check or git error.

1. Identify the thread (`t3_worktree_status` or `t3_thread_read` + `t3_worktree_list`), worktree path, and branch.
2. Verify via `git worktree list --porcelain` it's a linked worktree (not primary) and not on `main`/`master`/detached.
3. Check `git -C <worktree> status --porcelain` and whether `<branch>` is integrated into the specified target (default `main`/`origin/main`) via `git merge-base --is-ancestor`, `git cherry` (no `+` lines), or a merged PR for the exact head SHA.
4. **If clean and integrated:** from a surviving checkout, run `git worktree remove -- <path>` and `git branch -d <branch>` (`-D` only if `git cherry` or a merged PR proved all commits are in `<target>`).
5. **If not integrated or dirty:** in `<worktree>`, `git checkout -b <new-branch>`, commit any changes (`git add -A && git commit -m "<msg>"`), `git push -u origin <new-branch>`, then from a surviving checkout run `git worktree remove -- <path>`.
6. Settle the thread (`t3_thread_organize`, `action: "settle"`), and report the result.
