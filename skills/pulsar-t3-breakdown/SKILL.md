---
name: pulsar-t3-breakdown
description: Show stacked bars of T3 threads (or prompts in prompt mode) created, settled, archived, snoozed, and left open over a day or date range.
---

Use the user's local dates. Default to today and keep the original date range when refreshing a chart. Fetch fresh records across all T3 projects and deduplicate by thread ID. Exclude deleted threads and subagents. Recover threads omitted by the list from the local read-only T3 thread projection if available. Use lifecycle events and projection timestamps when reconstructing past states and report coverage gaps.

Classify each requested period independently. Use the state at local day end or range end, using the current time for an ongoing period. Each thread counts once in an outcome bar.

- Green: user-created during the period and settled by its cutoff.
- Orange: remaining user-created threads from the period that are archived or have an active snooze at the cutoff. An expired snooze is open. Count a thread with both states once.
- Red: remaining user-created threads from the period that are still open at the cutoff.
- Blue: threads created before the period that became settled during it and are still settled at the cutoff.

For a multi-day summary, default to **Over the period**. Recompute one bar from the full date range, using its start to distinguish new from older threads and its end to classify outcomes. A thread created Monday and settled Friday counts once as created and settled for the period. In Friday's daily bar, it counts as older and settled.

Use **Combined daily counts** only when the user explicitly asks to add the daily bars together. Sum each category across the daily bars. The same thread can contribute on multiple days, so report category counts as daily counts rather than unique threads.

For **prompt mode** (when the user asks for prompts or prompt mode), count human user prompts (`createdBy = "user"` / `role = "user"`) sent during the period instead of unique threads, excluding scheduled-task, `/compact`, and agent/system prompts, deleted threads, and subagents. Read prompt timestamps from the local read-only message projection if available and `t3_thread_read` for remote environments. Color each prompt by its target thread's outcome at the period cutoff using Green, Orange, Red, and Blue above, plus:

- Gray: prompts sent during the period to threads created before the period that are not settled at the cutoff.

Use T3 HTML preview and render tools to show proportional stacked bars with counts, dates, and a legend.
