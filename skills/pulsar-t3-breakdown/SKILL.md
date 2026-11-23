---
name: pulsar-t3-breakdown
description: Show a stacked bar of T3 thread creation, settlement, and archival.
---

Use the user's local date, defaulting to today. Keep the original date when refreshing a chart. Fetch fresh records across all T3 projects and deduplicate by thread ID. Exclude deleted threads and subagents. Recover archived threads omitted by the list from the local read-only T3 thread projection if available. Report coverage gaps.

For user-created threads from that date, use green for settled that day, orange for the rest archived by day end, and red for the rest still open. Use blue for threads created earlier and settled that day.

Use T3 HTML preview and render tools to show one proportional stacked bar with counts, date, and legend.
