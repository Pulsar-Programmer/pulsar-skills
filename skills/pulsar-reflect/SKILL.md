---
name: pulsar-reflect
description: Summarize recent commits grouped by day, folding merged PRs from other authors into one bullet. Use when asked to reflect on, review, or recap past work over a month or a configurable time range.
---

# Pulsar Reflect

Run `git log --branches --since="<range>" --date=short --pretty='%ad %an %h %s'` with the user's range (default: 1 month), ignoring internal refs like `refs/t3/*`. In a fork, add `--not --remotes=upstream` so synced upstream commits are excluded.

When a merge brings in someone else's PR or branch (not yours and not Claude's), fold its commits into one bullet summarizing the feature that landed. Keep your own commits and Claude's commits as individual bullets, give merges of your own or Claude's branches no bullet, and ignore routine branch/fork sync merges (like `Merge main into ...`) so they neither fold other work nor add a bullet. Read diffs only when a subject or PR summary is unclear.

Output only this, newest day first, with no other text:

```
##### October 26

- `29a40fa` — Polished interfaces, catalog copy, and physics content.
- `cbfeda8` — Finished Calc III Exam 2 course distillation.
```

Use one `#####` header per day with results, and one bullet per commit or folded PR: short hash, em dash, one past-tense sentence of at most about 12 words. List days with no results only when asked.
