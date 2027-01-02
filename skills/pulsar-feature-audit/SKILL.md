---
name: pulsar-feature-audit
description: Audit a given commit and its visible changes by running the app, exercising changed features, and presenting sharp screenshots with findings. Use for commit audits and visual feature walkthroughs. Read-only; never implement fixes.
---

# Pulsar Feature Audit

Audit the given commit by running the app and taking screenshots of it in action. Show the user visuals of all of the changes and what they look like. If no commit is given, ask which one.

Read only. Do not fix anything, change the project or the user's checkout, or touch real data or live services.

- Every visible change is shown actually being used, in each state and screen size the commit affects. List internal-only changes separately.
- Screenshots are real, come from that exact commit, and are not blurry, clipped, or blank. Look at each one before showing it. Keep them outside the repo, with no secrets or personal data in them.
- If something can't be run or reached, say so and audit the rest.

Start with the commit's hash and name and your verdict. Show the screenshots inline, grouped by feature, each with a short caption. Then list the problems you found, worst first, with how to reproduce them, what should have happened, and where in the code they come from. Separate what you saw from what you only suspect from the code. End with anything you could not check.
