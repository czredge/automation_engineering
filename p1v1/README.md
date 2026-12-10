# P1-V1 · How Computers Work

**Stage 1: Systems Foundations** · Lesson 1 of 88

> Every automation runs on a computer, and when one fails, the first question is what that computer was actually doing. Learn the four parts that hold the answer.

## Goal

Name the four core parts of a computer, say what each one does, and explain how they work together when you open a web page.

## Before you start

- **Builds on:** Nothing yet. This is the first lesson.
- **Time:** about 1 hour

## Your task

**Identify these components and explain how they interact.**

Find the four parts on your own machine. On Linux, run `lscpu`, `free -h`, `lsblk` and `ip addr`. On Windows, open Task Manager and select the Performance tab.

Write down the number of CPU cores, the total memory, the storage size and the IP address. Then explain, in one sentence, how the four parts work together.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

Each Linux command answers one question. In `lscpu`, the `CPU(s):` line gives the number of logical CPUs the operating system can schedule work on. In `free -h`, the `total` column of the `Mem:` row is the installed memory, shown in human-readable units. `lsblk` lists the disks and their partitions with their sizes; the disk itself is the top-level entry, such as `sda` or `nvme0n1`. In `ip addr`, ignore the loopback interface `lo`, whose address is always `127.0.0.1`; your machine's address is on the `inet` line of the other interface.

A good one-sentence answer names all four parts in order, for example: "Programs are loaded from storage into memory, the CPU runs them from memory, and the network interface sends and receives the data they exchange with other systems."

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[All lessons](../README.md) · [P1-V2 →](../p1v2/)
