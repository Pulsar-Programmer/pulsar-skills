---
name: pulsar-t3-export
description: Export a T3 Code thread with its metadata, runs, and full activity items to a portable JSON document.
---

Export a T3 Code thread to a self-contained JSON file for sharing or importing into another thread.

Resolve the target thread (default to the current thread, or locate by thread ID, `t3-thread://` link, or `t3_thread_search`/`t3_thread_list`; include `environmentId` for linked environments).

Read the entire thread from the beginning using `t3_thread_read` with `view: "activity"`, `afterPosition: -1`, `limit: 100`, and `maxCharsPerItem: 20000`. Paginate with `afterPosition: nextPosition` until `hasMore` is false. Whenever `textTruncated` is true, fetch remaining chunks with `itemId` and `textOffset: nextTextOffset` and concatenate them into the item's full `text`.

If the user asks to include child or subagent threads, also export any threads from `t3_thread_list` (`includeSubagents: true`) whose `parentThreadId` matches the target thread.

Write one formatted JSON file (default `<title-slug>-<short-id>.t3-thread.json` in the workspace or user-specified path) with top-level keys: `schemaVersion` (`1`), `exportedAt` (ISO-8601), `thread`, `runs`, `items`, and `childThreads` (when included).

If the user asks to sanitize before sharing, redact obvious secrets or tokens. Reply with a link to the exported JSON file, item/run counts, and the source thread's `link` verbatim.
