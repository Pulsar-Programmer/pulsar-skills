---
name: pulsar-create
description: Create or edit a concise skill in the pulsar-skills repository; wait for the user's OK before installing it for Codex, Claude Code, and Gemini/Antigravity, committing, and pushing.
---

# Pulsar Create

Create or edit `skills/<name>/SKILL.md` in the existing `pulsar-skills` repository, following its small-skill style: YAML name and description, then only essential instructions. Use the `pulsar-` prefix unless told otherwise. Validate the skill.

Prepare and validate the repo changes first. Do not install, update installed copies, commit, or push until the user gives an explicit "OK" approving the finished skill. An OK approving the finished skill authorizes installation in all four locations, committing, and pushing. Follow explicit installation, commit, or push instructions already given without asking again.

Run `cat` on every created or edited `SKILL.md` and show its complete final contents in the reply, along with planned installation paths, every time before waiting for the user's "OK". Honor any requested review before installing. Mention any existing unpushed commits before approval, since the push will include them.

After approval, install a copy in `~/.agents/skills/<name>` and symlink `~/.codex/skills/<name>`, `~/.claude/skills/<name>`, and `~/.gemini/config/skills/<name>` to it. Skip the symlink wherever the parent skills folder already resolves to `~/.agents/skills`, since linking there would nest a link inside the skill. Keep the installed copy identical to the repo version. Preserve unrelated existing files; stop on conflicting installs. Commit only the approved skill changes, then push the current branch to its remote and verify it is up to date.

Before the first edit in a thread, save the starting skill and supporting files as the thread baseline. For each review, compare the draft with both the last version shown in the thread, even if uninstalled, and the thread baseline. Use the baseline for both comparisons on the first review. For a new skill, use an empty baseline and show its full contents without diffs on the first review.

Store the baseline and latest snapshot separately under `$(git rev-parse --git-path skill-reviews)/<name>/` for the current thread. After computing both comparisons, save the exact reviewed skill and supporting files as the latest snapshot. After verifying installation, remove the latest snapshot and keep the baseline for later reviews in the same thread.

End each review with “Since last turn” and “Since thread start.” In each section, label each changed file outside its own `diff` block and include only exact added and removed lines prefixed with `+` or `-`. Say when a comparison has no changes.
