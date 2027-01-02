---
name: pulsar-review
description: Run a test server for every open PR, walk the user through what to check one PR at a time, and merge each PR when they approve. Use when asked to audit, test, or go through the open PRs.
---

# Pulsar Review

Spin up a test server for every open PR, then show the user through them one at a time: what to take a look at, then on to the next when they are done with that one.

Start with one table of all the open PRs in the order to review them: checks, how far behind they are, server link, and pages to look at. A PR that others build on comes first.

Then present only the first PR: its link, the exact pages to open, what changed, what to look for, and any caveats. Wait for the user. If they ask to see a different PR, show that one.

- **"OK merge" or similar:** merge the PR you just showed, then present the next one. Never merge a PR without the user's OK for that PR. Stop and tell them if it has conflicts, failing checks, or commits they haven't seen.
- **Skip:** move on.
- **Changes requested:** make them on that PR's branch, push, and show it again.
- **"Update" or "sync":** bring local `main`, the PR list, and the servers up to date with what was merged and pushed, then say what changed.

Every link works before you share it, and always shows the PR's latest commits. Fix servers that won't start, but report problems the PR itself causes. Leave the user's existing checkouts and uncommitted work alone. Ask before running code from an outside contributor.

When the PRs are done or the user stops, clean up the servers and worktrees you made, and list each PR as merged, skipped, or open.
