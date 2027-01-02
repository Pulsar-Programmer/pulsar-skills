---
name: pulsar-t3-breakdown
description: Show stacked bars of T3 threads (or prompts in prompt mode) created, settled, archived, snoozed, and left open over a day or date range.
---

# Pulsar T3 Breakdown

Show a stacked bar of what happened to the user's T3 threads over a day or date range. Default to today, in the user's local time.

Count every thread the user created across all projects, using fresh data. Leave out deleted threads and subagents. Count each thread once per bar, by where it stood at the end of the period, or right now if the period isn't over.

- **Green:** created in the period and settled.
- **Orange:** created in the period and archived or snoozed. A snooze that has run out counts as open.
- **Red:** created in the period and still open.
- **Blue:** created before the period, and settled during it.

For several days, show one bar per day if asked, and default the total to **Over the period**: one bar for the whole range, judged by where each thread ended up at the end of it. A thread created Monday and settled Friday is green for the week, even though it is blue in Friday's bar.

Only when the user asks to add the days together, show **Combined daily counts**. The same thread can count on more than one day there, so say these are not unique threads.

In **prompt mode**, count the prompts the user sent in the period instead of threads. Leave out scheduled, `/compact`, agent, and system prompts. Color each prompt by what happened to its thread, as above, plus:

- **Gray:** sent to a thread created before the period that is not settled.

Show the chart inline with counts, dates, and a legend. When refreshing a chart, keep its original dates. Say if any data is missing.
