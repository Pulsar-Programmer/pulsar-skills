---
name: pulsar-concurrent
description: Choose a working strategy that avoids blocking other agents or threads. Use when asked to work concurrently, stay out of other agents' way, or avoid blocking shared branches and checkouts.
---

# Pulsar Concurrent

Find a way to work that unblocks other agents. The user wants the work done without having to think about it blocking other threads.

If you are on `main` or a checkout others share, work in a new worktree or branch. Sometimes that doesn't make sense, like an upstream resync that has to happen on the main branch. Then decide for yourself what disrupts others least, and keep your changes to what the task needs.

Never disturb another agent's uncommitted work, and never force-push a shared branch. If you can't avoid blocking someone, stop and tell the user what is blocked and the safest next step.
