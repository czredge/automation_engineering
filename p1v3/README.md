# P1-V3 · Files, Processes, and Services Explained

Stage 1 · Systems Foundations · lesson 3 of 88

*Files, processes and services look alike until something breaks. Trace one application from its executable file to an always-on service.*

**Book:** *Automation Engineering*, chapter P1-V3. The chapter explains the lesson and links to its video.

## Goal

Find where programs, settings and logs live, read a Linux permission string, explain what a service and its unit file are, and trace a service from definition to process to port.

## Before you start

- **Builds on:** P1-V2 (processes, PIDs and users).
- **Time:** about 1.5 hours.
- **Needs:** a running service: best done after P1-V4, in your lab VM.

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Trace an application from executable to running service.**

On Linux, pick a service such as nginx or ssh. Use `systemctl` to find its unit file, then check the file, the processes and the port. On Windows, use the Print Spooler service: open the Services console, or query it with PowerShell.

Record the service name, startup type, executable path, file owner, process ID, and the account it runs as. Then draw the chain: service, definition, file, process.

## Lab walkthrough

**Best done after P1-V4.** The task works on any computer that already runs a service, such as `ssh` or `cron` on Linux, or the Print Spooler on Windows. Don't install anything on your everyday computer just for this task. The next lesson, P1-V4, builds your practice lab: watch this lesson now, then come back and do the task in your new lab VM.

In the lab VM, you can install nginx to match the video (`sudo apt install nginx`). `systemctl status nginx` shows whether it is enabled, its main PID and its processes. `systemctl cat nginx` prints the real unit file, which differs from the simplified one in the video. `ls -l /usr/sbin/nginx` shows the owner and permissions, and `ps -o pid,user,cmd -C nginx` shows the master process running as root and the workers as `www-data`. `sudo ss -ltnp` lists listening ports with the process behind each; without `sudo`, it can't show process names for sockets owned by root.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
