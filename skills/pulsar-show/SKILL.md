---
name: pulsar-show
description: Show what just changed as one tiny visual page, before and after, or open the running app to play with it. Use after an implementation when asked to show, see, or try the change.
---

# Pulsar Show

Show the user what the latest change did, so they can judge it in ten seconds. Subtract until only that is left. Do not edit source or fix anything; report a defect you notice in one line.

If the user says `play`, skip the page and follow `pulsar-select`. For a mobile app, leave it open on the changed screen in the simulator. Say one thing to try.

## Capture

Run the app on the changed code, with test data and no paid calls, and screenshot each change the user could notice. Crop to the changed area plus just enough around it to recognize the screen. Look at every image before using it.

- **Before:** include it only if you already have it or can capture it cheaply from the old code. New things have no before.
- **Nothing visible:** use the real output from before and after as text instead. If there is no such output either, skip the page and say what changed in one sentence.
- Never draw, mock up, or reuse an outdated screen as evidence.

## Page

Write `changes.json` outside the repository, then run `python3 <this skill's folder>/show.py changes.json out.html`. The script holds the whole design: do not write, read, or restyle its HTML.

```json
{
  "changes": [
    {
      "text": "Library has a new Composer tab.",
      "before": "/absolute/before.png",
      "after": "/absolute/after.png",
      "mark": [488, 28, 182, 48],
      "link": "http://localhost:3000/library"
    }
  ],
  "unseen": "iPhone, iPad, Android"
}
```

- **changes:** most noticeable first, five at most. Only `text` and `after` are required.
- **text:** one plain sentence of about 12 words saying what is different for the person using it.
- **before, after:** PNG paths, or the output itself as text; changed lines are highlighted. Give a pair the same crop. Matching whole-screen images become a slider.
- **mark:** `[x, y, width, height]` in the after image's pixels, ringing the change when it is not obvious.
- **link:** only a verified page that opens in the user's own browser, pairing or sign-in included. Leave that server running.
- **unseen:** changed screens and platforms you did not look at.

In T3 Code, check the page with `html_preview`, then show it with `html_render`. Elsewhere, link the file. Do not publish it unless asked.

Reply with at most one sentence, with no summary, file list, commits, or test results. The page is the answer.
