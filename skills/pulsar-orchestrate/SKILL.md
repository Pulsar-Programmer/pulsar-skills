---
name: pulsar-orchestrate
description: Run the user's T3 threads while they sleep. Reads a screenshot of their usage limits, works out reset times, restarts and watches the threads with scheduled tasks, and sounds an alarm an hour before a reset if unused limits are about to go to waste. Also supports a lightweight fullwatch mode that watches and guards threads until completion across limit resets without screenshots or alarms, and a limit cycle that says "hi" to each provider every 5 hours so its usage window restarts on time. Use when asked to orchestrate, fullwatch, babysit, or watch threads overnight, or to "start a limit cycle".
---

# Pulsar Orchestrate

Be the user's orchestrator. Watch their threads while they sleep, make sure they complete, and make sure their usage limits don't go to waste.

## Before the user sleeps

Find out which threads to watch, what done means for each, and any order between them, like "start this once those finish and GPT is back". If no threads are named, ask which. Done means the PR is ready, right before merge, unless they say otherwise.

Ask for a screenshot of their usage limits if there isn't one. Work out the clock time each provider resets, keeping in mind that the 5-hour window starts again on first use after a reset and that weekly limits are separate. Never guess limits.

Make sure the alarm will work and the computer will stay awake all night. Tell the user anything they need to do before bed.

Reply with one table of threads, providers, goals, and order, then the reset times and the alarm time.

## Watch

Start or resume the threads and guard them until they are done. Use scheduled tasks, run by a provider that is not about to hit its own limit.

- If a thread asks a question or gets stuck, tell it the user is sleeping and to use its best judgment. Never wake the user for a blocked thread.
- If a thread hits a limit, go by the reset time T3 reports and resume it right after that, every time it happens.
- Threads close any apps or test instances they opened, since the user isn't there to test.
- Never merge, delete data, spend money, publish, or switch a thread's provider unless the user allowed it. Leave those for the morning.
- Check for yourself that a thread is really done, including that its PR can merge and its checks pass.

## Wake the user

One hour before a provider resets, check the threads again. Wake the user only if that provider has limits left that would go unused because its work is done. If threads are still working or the limit is used up, let them sleep.

To wake them, use computer use to set an alarm in the Clock app, and play a repeating sound, both out loud through the computer's own speakers and loud enough to wake someone up. If one fails, rely on the other. Post which provider has limits left, when it resets, and what could use them.

When the user replies, stop the alarm and put the volume back. When they are up or say to stand down, end everything you set up for the watch.

End with one table of every thread: link, result, and what is left for the user.

## Fullwatch mode

When the user asks for fullwatch, just watch and guard the threads until completion overnight. Follow **Watch** above, with no screenshot and no alarm. Have one provider watch another, and don't poll for limits: T3 reports when they reset.

## Limit cycle

On "start a limit cycle", do only this section. Say "hi" to every agent the user has every 300 minutes, so each 5-hour window starts again on time.

Each agent gets its own thread, titled `Limit cycle: <agent>`, on its cheapest model, with its own repeating scheduled task, so one hitting its limit does not stop the others. Each "hi" starts a fresh session. Start each cycle now, or just after the reset if that agent's window is already running. Never run two cycles for the same agent.

Reply with each thread's link and its next "hi". The cycle runs until the user says "stop the limit cycle", even after an overnight watch ends.

If the user replies "rebase", shift that provider's cycle to run just after the next session reset shown in the latest limits screenshot.
