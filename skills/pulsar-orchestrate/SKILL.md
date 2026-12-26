---
name: pulsar-orchestrate
description: Run the user's T3 threads while they sleep. Reads a screenshot of their usage limits, works out reset times, restarts and watches threads on Maze and Mazetic, and sounds an alarm an hour before a reset if something is stuck. Also runs a limit cycle that says "hi" to each provider every 5 hours so its usage window restarts on time. Use when asked to orchestrate, babysit, or watch threads overnight, or to "start a limit cycle".
---

# Pulsar Orchestrate

## Set up while the user is awake

1. Get the threads to watch, what "done" means for each, and any order between them (such as "start this once those finish and GPT is back"). If none are named, list recent unsettled threads on both Macs and ask which. Done defaults to: PR ready, right before merge. Never merge unless told to.
2. Ask for a screenshot of the Claude and Codex usage limits, unless one is already attached. Do not guess limits without it.
3. Calculate each provider's next reset as a clock time: screenshot time (from its filename or menu bar, else ask) plus the time remaining shown. The 5-hour window starts again on first use after a reset, so recalculate then. Keep weekly limits separate; a 5-hour reset does not clear them. The alarm time is one hour before the reset. If a limit cycle is running, check its last pings too.
4. Check both Macs, Maze and Mazetic, with `t3_environment_links`, and link a missing one now, since linking needs the user's approval. Ask which Mac they sleep near; default to this one.
5. On the alarm Mac, check that `cua-driver permissions status` shows both permissions on. If `cua-driver status` says the daemon is stopped, start `cua-driver serve` in the background. Keep the Mac awake with `caffeinate -i` until the watch ends, and ask the user to leave it plugged in, unlocked, with the lid open.
6. Reply with one table: thread, Mac, provider, goal, and order. Below it, give each reset time, the alarm time, and anything the user must do before bed.

## Watch

1. Start or resume the threads with `t3_thread_send`. Tell each one its goal, that the user is asleep, to use its best judgment, and to close any apps or test instances it opened and not launch more.
2. Check every 10 minutes or so using your own timer or `schedule_task` bound to this thread. Run on a provider that is not close to its limit. Read only new messages.
3. If a thread asks a question or stalls, tell it the user is asleep and to use its best judgment. That does not cover merging, deleting data, spending money, or publishing; leave those for the morning.
4. If a thread hits a limit, resume it just after that provider's reset. Confirm the provider answers before starting work that depends on it. Switch a thread's provider only if the user allowed it.
5. Confirm "done" yourself: the run is complete, the PR is mergeable, and its checks pass.

## Limit cycle

A limit cycle sends "hi" to each agent every 300 minutes, so its next 5-hour window starts on time. Each agent has its own scheduled task, so one hitting its limit does not stop the others. On "start a limit cycle", do only this section.

1. Check `list_scheduled_tasks` on both Macs, including their "No project" projects, for a cycle already running (titles like `5h ping` or `Limit cycle`). Never run two for the same agent.
2. This thread is the orchestrator. For Claude, GPT (Codex), and Antigravity, use `t3_thread_launch` to start one scratch thread each, on that agent's cheapest model, titled `Limit cycle: <agent>`. Launch it now, or if that agent's window is already active, with a one-time `schedule_task` for just after its reset. Get reset times from a limits screenshot.
3. Send each thread: "The user asked for this. Call `schedule_task` with title `Limit cycle: <agent>`, prompt `hi`, `bindToCurrentThread` true, `freshSession` true, and schedule `{type: 'interval', everyMs: 18000000}`. Reply with the next run time."
4. Confirm all three tasks exist, then reply with each agent's thread link and next "hi".

It repeats until the user says "stop the limit cycle"; then delete the tasks. Ending an overnight watch does not stop it.

## Wake the user

At the alarm time, check every thread on both Macs again. Sound the alarm only if one is blocked, failed, or stopped by a limit and you cannot fix it, or if the user asked to be woken for unused limits. Otherwise let them sleep.

1. On the alarm Mac, unmute and turn up the speakers: `osascript -e 'set volume output volume 100 without output muted'`. Check that the output device is the built-in speakers, not headphones.
2. With Cua (`cua-driver`), open Clock, add an alarm for the next minute or two, and read it back to confirm it is on.
3. Also loop a sound for up to 10 minutes: `for i in {1..200}; do afplay /System/Library/Sounds/Sosumi.aiff; sleep 2; done`.
4. If either fails, start a thread on the other Mac with `t3_thread_launch` and tell it to do these same steps there. On Mazetic, use the `ComputerUse` project.
5. Post what is stuck, on which Mac, and the one decision needed, so it is the first thing the user reads.

When the user replies, stop the sound, delete the alarm you added, and restore the volume. If they say they are awake or to stand down, also cancel the timers and scheduled tasks for this watch and stop `caffeinate`.

End with one table of every thread: link, result, and what is left for the user.
