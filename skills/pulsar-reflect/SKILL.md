---
name: pulsar-reflect
description: Summarize recent commits grouped by day, folding merged PRs from other authors into one bullet. Use when asked to reflect on, review, or recap past work over a month or a configurable time range.
---

# Pulsar Reflect

Take a look at all the commits made in the past month, or whatever time range the user gives, across all branches. Sort them by day and summarize each one in one bullet.

Commits by the user or Claude each get their own bullet. When someone else's PR was merged in, fold it into one bullet saying what feature landed. Leave out fork syncs, commits that only came from upstream, and other routine merges.

Output only this, newest day first, with no other text:

```
##### October 26

- `29a40fa` — Polished interfaces, catalog copy, and physics content.
- `cbfeda8` — Finished Calc III Exam 2 course distillation.
```

Keep each bullet to one past-tense sentence of about 12 words. Mention days with nothing only when asked.
