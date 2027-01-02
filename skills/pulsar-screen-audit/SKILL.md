---
name: pulsar-screen-audit
description: Capture UI screens across viewports, platforms, and states, then build an interactive HTML gallery with numbered callout markers, leader lines, and a clickable legend. Read-only; never edit product code.
---

# Pulsar Screen Audit

Take screenshots of the app's screens and annotate every single component on them, so the user can decide what to cut, what to add, and what to move. Show it as one interactive page.

Read only. Never change product code or the user's data, and keep everything you make outside the repo.

Cover the screens or flow the user asks for, on all screen types: desktop, tablet, and phone, and each platform the app runs on. Show them in a busy, realistic setting with sample data, plus the states that matter, like empty, open menus, and errors. Use only real screenshots, and say which ones you couldn't get.

The page is one HTML file that opens anywhere:

- A tab for each screen (`A`, `B`, `C`), with a note of its platform, size, and state.
- A numbered marker for every component, with a line pointing exactly at it. Markers never cover each other or the thing they point to.
- A legend beside it, grouped by area, giving each component's ID (`A01`, `A02`), name, and a short note on what it does or what is wrong with it.
- Clicking a marker or its legend row highlights both. Markers can be turned off.

Try the page yourself before showing it. Show it inline where you can, and always link the file. Then sum up what you found by ID, so the user can answer with things like "cut **A11**".
