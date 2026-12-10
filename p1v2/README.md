# P1-V2 · What Happens When You Run a Program

Stage 1 · Systems Foundations · lesson 2 of 88

*Double-click an icon and a dozen things happen in under a second. Follow a program from a file on disk to a running process, step by step.*

**Book:** *Automation Engineering*, chapter P1-V2. The chapter explains the lesson and links to its video.

## Goal

Explain how a file becomes a process, what a PID, a parent and a user are, how the scheduler shares CPU cores, and which resources the operating system tracks for each process.

## Before you start

- **Builds on:** P1-V1 (CPU, memory, storage).
- **Time:** about 1 hour.

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `report.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Observe a program starting and using resources.**

Start a program and watch it run. On Linux, start a harmless program such as `sleep 300 &`, then find it with `ps` and watch it with `top`. On Windows, start Notepad, then find it on the Details tab of Task Manager.

Record its name, PID, parent, user and memory use. Then stop the process, and confirm that it's gone.

## Lab walkthrough

On Linux, `sleep 300 &` prints the new process's PID. `ps -o pid,ppid,user,rss,cmd -p <PID>` shows the PID, the parent's PID (`ppid`), the user and the memory in use (`rss`, in kilobytes) in one line. Look up the parent with `ps -p <PPID>`: it should be your shell. Stop the process with `kill <PID>`, using the PID your own shell printed, and run the same `ps` command again: it should print only the header.

On Windows, the Details tab can show extra columns; right-click a column header and add the user name. The parent isn't a column there; PowerShell can show it with `Get-CimInstance Win32_Process -Filter "Name='notepad.exe'"`.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
