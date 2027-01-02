---
name: pulsar-expand
description: Expand a list of goals, open PRs, or issues into separate T3 Code threads grouped together under a properly capitalized group title, with PRs and their linked issues attached. Use when asked to expand goals, PRs, or issues into threads.
---

# Pulsar Expand

Create one T3 Code thread for each goal, PR, or issue, grouped with the parent thread that spawned them. "Each PR" means every open PR, drafts included.

- **Empty:** threads start with no text in them, unless the user asks each one to do something.
- **Titled:** every thread has a good, capitalized title: `PR #<number>: <title>`, `Issue #<number>: <title>`, or a short Title Case name for a goal. The group has a proper title too, like `PRs on Portfolio`.
- **Linked:** a PR's thread is linked to the PR and to the issues that PR addresses, not ones it only mentions. An issue's thread is linked to the issue.
- **Ready to work in:** a PR's thread has its own worktree on that PR's branch, including PRs from forks. Goals and issues that change code get their own worktree from the latest default branch.
- **No duplicates:** reuse a thread that already exists for an item, and add any missing links. Leave settled threads settled.

Only set up the threads. Check that they all exist with their links and group, then reply with a table, newest first: thread link, item, linked PRs and issues, and whether it is new or existing. List anything that failed.
