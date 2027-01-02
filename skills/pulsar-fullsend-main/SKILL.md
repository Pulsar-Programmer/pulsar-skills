---
name: pulsar-fullsend-main
description: Commit the current work, merge it into local main, then delete the current worktree and branch. Use when asked to fullsend or commit, merge to main, and clean up.
---

# Pulsar Fullsend Main

Commit, merge to local `main`, then delete this worktree and this branch. Being invoked is the go-ahead for all of it, so do not ask again.

Don't stop on a failure. Babysit it: see the errors, fix them, and then merge successfully. Stop only for a blocker you can't safely resolve, and say what it is. Never bypass a failing check.

- The main checkout does not need to be clean. Merge when things are compatible, and leave everyone's uncommitted changes as they were.
- You may reconcile overlapping work, provided no other agent is editing those files while you do it. If you can't confirm that, stop.
- Never force or discard work. If it is unclear which changes are meant to go in, stop and ask.
- Only this task's commits land on `main`. If the branch comes from old history that `main` no longer has, bring over just the task's commits.
- Delete the worktree and branch only once `main` has all of the work. Never delete `main` or the primary checkout.

Do not push or delete remote branches unless asked. Report the commit and what was cleaned up.
