---
name: pulsar-concurrent
description: Choose a working strategy that avoids blocking other agents or threads. Use when asked to work concurrently, stay out of other agents' way, or avoid blocking shared branches and checkouts.
---

# Pulsar Concurrent

Before making changes, inspect the repo state (branch, worktree, uncommitted edits, and active locks or shared outputs) and pick the least disruptive way to work so other agents stay unblocked.

- On a shared checkout or default branch (`main`/`master`), create and work in a new git worktree or branch instead of editing in place.
- When isolation would break or complicate the task (for example, an upstream resync or operations that must update the primary branch or checkout), stay on the required branch or checkout, keep edits minimal and scoped, and avoid touching unrelated files.
- Preserve existing uncommitted changes. Never stash, reset, switch branches over dirty work, or force-push in a shared checkout.
- If a conflict, lock, or unavoidable overlap blocks safe concurrent work, stop and explain what is blocked and the safest next step.
