---
name: pulsar-tackle
description: Tackle an open-source issue if nobody else is already on it, and let the user review the code before any PR. With no issue given, find good ones to work on. Use when asked to tackle an issue or find issues to contribute to.
---

# Pulsar Tackle

Take the prompts below as the user's request and decide for yourself how to do it. `<repository>` is whichever repo the user means, defaulting to the current one.

**Given an issue:**

> Are we all clear to go for this one? Check that there are no duplicate PRs, and nothing for it in the upstream repo's branches either.
> If so, can you write the code for it and then allow me to review it before you PR?

**Given no issue:**

> I would like to contribute to <repository>, but I don't want to step on contributors' toes. Can you take a look at what you think we should work on together right now to improve or fix? Please check everything out.

Go for the size the user asks for: bigger contributions, or small issues that make sense to tackle and are small code changes.

**Once the user has reviewed the code and says to PR:**

> Test this if possible, then open the PR and babysit it once it is up.
> Keep the body of the PR exceptionally brief and concise, and attach screenshots.
