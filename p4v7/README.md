# P4-V7 · Integration Patterns

Stage 4 · APIs and Integration · lesson 46 of 88

*Seven scripts connect five systems, two of them owned by nobody. Deliver the same six events to a failing chat system two ways: directly, which loses four, and through a queue, which retries three, sets one aside as a dead letter, and quietly changes the order.*

**Book:** *Automation Engineering*, chapter P4-V7. The chapter explains the lesson and links to its video.

## Goal

Map existing integrations, compare point-to-point links with a hub, choose synchronous or asynchronous delivery, use a durable queue with retries and dead letters, and handle the ordering a queue changes.

## Before you start

- **Builds on:** P4-V4 (retries and backoff), P4-V5 (events).
- **Time:** about 2 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `direct.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Redraw a tangle of five direct integrations as a hub with a queue, and explain the trade-offs.**

Map every direct link with its owner, and redraw it as a hub with a queue. Then make the target fail, and compare direct delivery with the queue. Write down the trade-offs, including order, and who will watch the dead letters.

## Lab walkthrough

The lesson used Python 3.13; the full log is in `runs.log`. Draw the "before" map with one arrow per link, labeled with its owner, its trigger and where its credential lives; unknown owners are findings in themselves. For the comparison, run `direct.py` and the queued version against the same chat failure and put the results side by side: delivered, lost, retried, dead.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
