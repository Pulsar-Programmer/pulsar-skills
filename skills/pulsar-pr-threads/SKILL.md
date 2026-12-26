---
name: pulsar-pr-threads
description: Open a T3 Code thread in its own worktree for every open PR, with the PR and its issues linked so they show beside the thread. Use when asked to open, create, or sync threads for the open PRs.
---

# Pulsar PR Threads

Only set the threads up. Do not build, test, review, or change any PR unless the user asks.

1. List every open PR in the repo, drafts included, and get the issues each one closes: `gh pr list --state open --limit 1000 --json number,title,url,headRefName,isCrossRepository,closingIssuesReferences`. Add issues the PR title or body clearly says it addresses, but not ones it only mentions.
2. List the project's existing threads, following every page, including settled ones. Match them to PRs by linked PR or by `PR #<number>:` title. Reuse a match, leaving settled threads settled, and never open a second thread for the same PR.
3. For each PR without a thread, call `t3_thread_launch` with the title `PR #<number>: <PR title>`, no message, and a `worktree` workspace strategy: `baseRef` is `origin/<head branch>`, `startFromOrigin` is true. For a fork PR, fetch `pull/<number>/head` into a local branch `pr-<number>` and use that as `baseRef` with `startFromOrigin` false.
4. On every matched and new thread, link the PR with `link_pull_request` and each of its issues with `link_issue`, passing that thread's `threadId`. Skip links that already exist. Put ungrouped PR threads into one group with `t3_thread_group` (reusing an existing PR group or creating a new one).
5. Start only the new threads, since an idle thread does not show its PR. Send each one: "Reply with only this link: [PR #<number> · <PR title>](<PR URL>). This is an introduction. Do not use tools or change code. For later work, push to the PR's branch `<head branch>`, not this worktree's own branch." For a fork PR, name the fork's branch, and say to ask before pushing.
6. Check that each new thread's intro finished and its PR is linked. Retry a failed step once, reusing its `clientRequestId`, then report it.

Reply with one table, newest PR first: thread link, PR, issues, and whether the thread is new or already existed. List any failures below it.
