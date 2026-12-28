---
name: pulsar-expand
description: Expand a list of goals, open PRs, or issues into separate T3 Code threads grouped together under a properly capitalized group title, with PRs and their linked issues attached. Use when asked to expand goals, PRs, or issues into threads.
---

# Pulsar Expand

Create one T3 Code thread per goal, PR, or issue, and group them together. Only set up the threads unless the user asks each thread to execute work.

1. **Resolve items to expand**:
   - **PRs** (e.g. "each PR"): list every open PR, drafts included, with `gh pr list --state open --limit 1000 --json number,title,url,headRefName,isCrossRepository,closingIssuesReferences`. Collect its closing issues plus any issues the PR title or body clearly says it addresses (not mere mentions).
   - **Issues**: list matching issues (e.g. via `gh issue list`) and keep their numbers/URLs.
   - **Goals**: extract each distinct goal from the prompt or current thread, noting any referenced PRs or issues.
2. **Deduplicate against existing threads**: list the project's existing threads with `t3_thread_list` (all pages, including settled ones). Match by linked PR, linked issue, or title (`PR #<number>:`, `Issue #<number>:`). Reuse matches, leave settled threads settled, and never open a duplicate thread.
3. **Launch missing threads** with `t3_thread_launch`:
   - **Titles**: use a proper capitalized title—`PR #<number>: <PR title>` for PRs, `Issue #<number>: <Issue title>` for issues, or a concise Title Case summary for general goals.
   - **Message**: omit `message` so threads start idle with no text, unless the user explicitly asked each thread to run a prompt.
   - **Workspace**: for PRs, use `worktree` with `baseRef: origin/<headRefName>` and `startFromOrigin: true` (for fork PRs, fetch `pull/<number>/head` into `pr-<number>` and use `baseRef: pr-<number>`, `startFromOrigin: false`). For code-changing goals/issues, use `worktree` from `origin/<default>` (`startFromOrigin: true`); otherwise omit `workspaceStrategy`.
4. **Link PRs and issues**: on every new and matched thread, link any PR with `link_pull_request` and any issue (including a PR's closing/addressed issues) with `link_issue`, passing `threadId`. Skip links that already exist.
5. **Group threads**: put all expanded threads (and the parent thread if ungrouped) into one group with `t3_thread_group`. Reuse an existing matching group, or create one with a clean capitalized title derived from the parent thread or project/topic (e.g. `PRs on Portfolio`) and an unused Lucide icon color.
6. **Verify**: confirm each new thread exists and has its links and group applied. Retry a failed step once (reusing `clientRequestId` for launches).

Reply with a table (newest PR/item first): thread `link` verbatim, goal/PR/issue, linked issues/PRs, and whether the thread is new or existing. List any failures below it.
