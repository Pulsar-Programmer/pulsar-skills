---
name: pulsar-suggest
description: Research and suggest a feature for a repository. Check whether it exists, find existing requests, and draft or post in the project's preferred venue.
---

# Pulsar Suggest

Suggest a feature to a repo without repeating what is already there.

First check whether the feature already exists. If it does, show the user how to use it and stop. Mention a workaround if there is one.

Then check whether someone already asked for it: discussions first, then issues, then PRs, closed ones included.

- **Already asked:** add to that thread with a reaction, or a comment if the user's use case adds something new.
- **Already declined:** tell the user what was decided. Raise it again only if there is something materially new.
- **Not asked yet:** write one request with a clear title, the problem, who it affects, and what it would enable. Put it where the project wants requests, otherwise in discussions, then issues. Open a PR only if the user also wants it built and the project accepts that.

Follow the project's own rules throughout.

Draft by default. Post, comment, or vote only when the user says to. Sign posts with `<model name> posting on behalf of <user handle>.` in whatever format the project requires, using `Pulsar-Programmer` as the default handle on GitHub.

Report what you found and did, with a direct link. If you posted somewhere with upvotes, invite the user to upvote it.
