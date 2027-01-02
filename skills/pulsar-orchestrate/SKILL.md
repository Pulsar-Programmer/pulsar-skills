---
name: pulsar-orchestrate
description: Run the user's T3 threads while they sleep. Reads a screenshot of their usage limits, works out reset times, restarts and watches the threads with scheduled tasks, and sounds an alarm an hour before a reset if unused limits are about to go to waste. Also supports a lightweight fullwatch mode that watches and guards threads until completion across limit resets without screenshots or alarms, and a limit cycle that says "hi" to each provider every 5 hours so its usage window restarts on time. Use when asked to orchestrate, fullwatch, babysit, or watch threads overnight, or to "start a limit cycle".
---

# Pulsar Orchestrate

## Set up while the user is awake

1. Get the threads to watch, what "done" means for each, and any order between them (such as "start this once those finish and GPT is back"). If none are named, list recent unsettled threads and ask which. Done defaults to: PR ready, right before merge. Never merge unless told to.
2. Ask for a screenshot of the usage limits for each provider in use, unless one is already attached. Do not guess limits without it.
3. Calculate each provider's next reset as a clock time: screenshot time (from its filename or menu bar, else ask) plus the time remaining shown. The 5-hour window starts again on first use after a reset, so recalculate then. Keep weekly limits separate; a 5-hour reset does not clear them. The alarm time is one hour before the reset. If a limit cycle is running, check its last pings too.
4. Check that the alarm will work: `cua-driver permissions status` shows both permissions on, and if `cua-driver status` says the daemon is stopped, start `cua-driver serve` in the background. Without `cua-driver`, use another computer-use tool, or rely on the sound alone. Run `caffeinate -i` until the watch ends, and ask the user to leave the computer plugged in, unlocked, and open.
5. Reply with one table: thread, provider, goal, and order. Below it, give each reset time, the alarm time, and anything the user must do before bed.

## Watch

1. Start or resume the threads with `t3_thread_send`. Tell each one its goal, that the user is asleep, to use its best judgment, and to close any apps or test instances it opened and not launch more.
2. Check with a `schedule_task` bound to this thread, every 10 minutes, plus a one-time task at the alarm time. Run on a provider that is not close to its limit. Read only new messages.
3. If a thread asks a question, stalls, or is blocked, tell it to go ahead, that the user is asleep, and to use its best judgment. That does not cover merging, deleting data, spending money, or publishing; leave those for the morning. Never wake the user for a blocked thread.
4. If a thread hits a limit, read the reported reset time from the limits screenshot or `t3_thread_read`, then schedule a one-shot `schedule_task` on another provider just after that reset to resume via `t3_thread_send` (repeating if another limit hits). Confirm the provider answers before starting work that depends on it. Switch a thread's provider only if the user allowed it.
5. Confirm "done" yourself: the run is complete, the PR is mergeable, and its checks pass.

## Fullwatch mode

When the user asks for fullwatch (or just to watch and guard threads until completion overnight without an alarm):

1. Skip the limits screenshot, `cua-driver`, and **Wake the user** alarm steps. Still run `caffeinate -i` if needed to keep the machine awake.
2. Get the target threads and what "done" means (default: PR ready, right before merge; never merge unless told to).
3. Follow **Watch** above: guard the threads with a 10-minute `schedule_task` on another provider (unblocking stalls with best judgment, never merging/deleting/spending/publishing), and on any limit hit, read the reported reset time with `t3_thread_read` and schedule a one-shot `schedule_task` on another provider just after reset to resume via `t3_thread_send`, repeating until done.

## Limit cycle

If the user replies "rebase", shift that provider's five-hour limit cycle to run just after the next session reset shown in the latest limits screenshot.

A limit cycle sends "hi" to each agent every 300 minutes, so its next 5-hour window starts on time. Each agent has its own scheduled task, so one hitting its limit does not stop the others. On "start a limit cycle", do only this section.

1. Check `list_scheduled_tasks`, including the "No project" project, for a cycle already running (titles like `5h ping` or `Limit cycle`). Never run two for the same agent.
2. This thread is the orchestrator. For each provider the user has (such as Claude, Codex, and Antigravity), use `t3_thread_launch` to start one scratch thread on that agent's cheapest model, titled `Limit cycle: <agent>`. Launch it now, or if that agent's window is already active, with a one-time `schedule_task` for just after its reset. Get reset times from a limits screenshot.
3. Send each thread: "The user asked for this. Call `schedule_task` with title `Limit cycle: <agent>`, prompt `hi`, `bindToCurrentThread` true, `freshSession` true, and schedule `{type: 'interval', everyMs: 18000000}`. Reply with the next run time."
4. Confirm every task exists, then reply with each agent's thread link and next "hi".

It repeats until the user says "stop the limit cycle"; then delete the tasks. Ending an overnight watch does not stop it.

## Wake the user

At the alarm time, check every thread again. Sound the alarm only if a provider has limits left that will go unused before its reset: its work is done and it has not hit its limit. If threads are still working, or the limit is already used up, let the user sleep. Get blocked threads moving yourself instead of waking them.

1. Note the current volume, then unmute and turn up the speakers: `osascript -e 'set volume output volume 100 without output muted'`. Check that the output device is the built-in speakers, not headphones.
2. With Cua (`cua-driver`), open Clock, add an alarm for the next minute or two, and read it back to confirm it is on.
3. Also loop a sound for up to 10 minutes: `for i in {1..200}; do afplay /System/Library/Sounds/Sosumi.aiff; sleep 2; done`.
4. If the Clock alarm fails, keep the sound loop going.
5. Post which provider has limits left, when it resets, and what could use them, so it is the first thing the user reads.

When the user replies, stop the sound, delete the alarm you added, and restore the volume. If they say they are awake or to stand down, also delete the scheduled tasks for this watch and stop `caffeinate`.

End with one table of every thread: link, result, and what is left for the user.
