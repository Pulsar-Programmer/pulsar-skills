---
name: pulsar-show
description: Show what just changed as one tiny visual page, before and after, or open the running app to play with it. Use after an implementation when asked to show, see, or try the change.
---

# Pulsar Show

Show the user what the latest change did, so they can judge it in ten seconds. Focus is subtraction: keep only what does that. Do not edit source or fix anything; report a defect you notice in one line.

If the user says `play`, skip the page and follow `pulsar-select`. For a mobile app, leave it open on the changed screen in the simulator. Say one thing to try.

## What to show

Show each change the user could notice, from the real app running the changed code, cropped to the change plus just enough around it to recognize the screen. Use test data and no paid calls. Look at every image before using it.

- **Before:** include it only if it is cheap to get. New things have no before.
- **Nothing visible:** show the real output from before and after as text. If there is none, skip the page and say what changed in one sentence.
- Never draw, mock up, or reuse an outdated screen as evidence.

## Page

The bundled `show.py` holds the whole design, so never write or restyle the HTML yourself. Describe the changes in a `changes.json` outside the repository and run `python3 <this skill's folder>/show.py changes.json out.html`.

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
- **before, after:** PNG paths, or the output itself as text. Give a pair the same crop.
- **mark:** `[x, y, width, height]` in the after image's pixels, to ring a change that isn't obvious.
- **link:** only a page you know opens in the user's own browser. Leave that server running.
- **unseen:** changed screens and platforms you did not look at.

Show the page inline where you can, otherwise link the file. Do not publish it unless asked.

Reply with at most one sentence, with no summary, file list, commits, or test results. The page is the answer.
