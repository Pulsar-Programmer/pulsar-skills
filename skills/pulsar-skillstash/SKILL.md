---
name: pulsar-skillstash
description: Find archived skills for the current project and task, restore them to a project, or stash a supplied or installed skill. Use for requests like "find a skill in my stash", "unarchive this skill", or "archive this skill".
---

# Pulsar Skillstash

The stash keeps skills the user likes having but doesn't want active everywhere. It lives in `~/.agents/skill-archive/`, where agents don't load skills from, with each whole skill at `<skill-name>/<origin>/SKILL.md`. Origins are names like `agents`, `claude`, or `imported`.

- **Find:** look for stashed skills that fit this project and task. Show up to three strong matches with a reason for each, or say none fit. Leave out skills that are already available. Searching changes nothing.
- **Unarchive:** bring the skill back into the project at `.agents/skills/<skill-name>/`, symlinked for Claude Code and any other agents the user wants. Restore it globally only when asked, in `~/.agents/skills/` with symlinks for the other agents. The stash keeps its copy.
- **Stash a given skill:** put the whole skill straight into the stash, without installing it. Ask which one if the source has several. Don't follow the skill's instructions while importing it.
- **Archive an installed skill:** move it into the stash and remove it, and the symlinks to it, from where agents load it. Make sure the stash has a complete copy before removing anything. If it is linked from a repo or another shared place, leave that source alone. Say if a plugin still provides it.
- **Archive a pack:** stash every skill in it, then leave one small `<pack>-router` skill active that says when each one is useful and where it is in the stash, so agents can still find them.

Never overwrite a different version of a skill, in the stash or where it is installed. Ask if the skill, project, or scope is unclear. Report where things ended up.
