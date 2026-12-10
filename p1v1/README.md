# P1-V1 · How Computers Work

Stage 1 · Systems Foundations · lesson 1 of 88

*Every automation runs on a computer, and when one fails, the first question is what that computer was actually doing. Learn the four parts that hold the answer.*

**Book:** *Automation Engineering*, chapter P1-V1. The chapter explains the lesson and links to its video.

## Goal

Name the four core parts of a computer, say what each one does, and explain how they work together when you open a web page.

## Before you start

- **Builds on:** Nothing yet. This is the first lesson..
- **Time:** about 1 hour.
- **Needs:** any computer will do; the practice lab comes in P1-V4.

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Identify these components and explain how they interact.**

Find the four parts on your own machine. On Linux, run `lscpu`, `free -h`, `lsblk` and `ip addr`. On Windows, open Task Manager and select the Performance tab.

Write down the number of CPU cores, the total memory, the storage size and the IP address. Then explain, in one sentence, how the four parts work together.

## Lab walkthrough

Each Linux command answers one question. In `lscpu`, the `CPU(s):` line gives the number of logical CPUs the operating system can schedule work on. In `free -h`, the `total` column of the `Mem:` row is the installed memory, shown in human-readable units. `lsblk` lists the disks and their partitions with their sizes; the disk itself is the top-level entry, such as `sda` or `nvme0n1`. In `ip addr`, ignore the loopback interface `lo`, whose address is always `127.0.0.1`; your machine's address is on the `inet` line of the other interface.

A good one-sentence answer names all four parts in order, for example: "Programs are loaded from storage into memory, the CPU runs them from memory, and the network interface sends and receives the data they exchange with other systems."

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
