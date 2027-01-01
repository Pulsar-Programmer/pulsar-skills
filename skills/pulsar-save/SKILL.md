---
name: pulsar-save
description: Save a T3 Code thread as a readable Markdown file (default) or full JSON trace in a project's Threads/ folder or a specified path, and settle the thread. Successor to pulsar-t3-export.
---

# Pulsar Save

Save a T3 Code thread to the filesystem—readable Markdown by default to preserve what was discussed, decided, and built, or a full `.t3-thread.json` trace when requested—and settle the source thread.

1. **Resolve the target thread**: default to the current thread, or locate by thread ID, `t3-thread://` link, or `t3_thread_search`/`t3_thread_list` (include `environmentId` for linked environments).
2. **Read the entire thread**: call `t3_thread_read` with `view: "activity"`, `afterPosition: -1`, `limit: 100`, and `maxCharsPerItem: 20000`. Paginate with `afterPosition: nextPosition` until `hasMore` is false. Whenever `textTruncated` is true, fetch remaining chunks with `itemId` and `textOffset: nextTextOffset` and concatenate them into the item's full `text`.
   - If asked to include child or subagent threads, also read any threads from `t3_thread_list` (`includeSubagents: true`) whose `parentThreadId` matches the target thread.
3. **Choose destination**:
   - Default to `<workspace>/Threads/YYYY-MM-DD-<title-slug>-<short-id>.<ext>` (using the thread's creation date so files sort chronologically; create `Threads/` if needed).
   - If the user specifies a folder, write that same filename inside it; if they specify a file path, write there.
4. **Write the file**:
   - **Markdown (default, `.md`)**:
     - Frontmatter/header: `title`, `threadId`, verbatim `t3-thread://` `link`, `project`/`branch` (if any), `createdAt`, `savedAt`, and `status` (`settled` unless kept open).
     - **Summary**: concise recap of the goal, key decisions, what was built or left unfinished, and any file, PR, or issue links.
     - **Conversation**: user prompts and assistant replies in order, keeping code blocks and key file paths. Omit raw tool outputs and terminal/search dumps unless asked (if requested, collapse them in `<details>` blocks).
   - **Full JSON (`.t3-thread.json`, when asked for JSON, raw traces, or lossless export)**:
     - Formatted JSON with top-level keys: `schemaVersion` (`1`), `exportedAt` (ISO-8601), `thread`, `runs`, `items`, and `childThreads` (when included).
   - If the user asks to sanitize before sharing, redact obvious secrets or tokens.
5. **Settle and reply**:
   - Settle the target thread with `t3_thread_organize` (`action: "settle"`) unless the user asks to keep it open.
   - Reply with a link to the saved file, item/run counts (when relevant), whether the thread was settled, and the source thread's `link` verbatim.
