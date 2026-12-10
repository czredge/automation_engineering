# P2-V1 · Command-Line Scripting

Stage 2 · Automation and AI · lesson 13 of 88

*Stop checking servers by hand. Write a script that reports service, disk and network health in one run, and tells a scheduler whether everything passed.*

**Book:** *Automation Engineering*, chapter P2-V1. The chapter explains the lesson and links to its video.

## Goal

Write a Bash script with variables, conditions, loops, exit codes and deliberate error handling, and recognize the same ideas in PowerShell.

## Before you start

- **Builds on:** P1-V3 (services), P1-V6 (gateway), P1-V7 (checks in order).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `lab-status.sh`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Collect service, disk, and network status.**

Write `lab-status.sh` in your lab VM. Check at least two services, disk usage on the root file system, and whether the default gateway responds. Print one clear line per check, and exit with zero if everything passed or one if anything failed.

Test both paths: run it normally, then stop nginx and run it again. Confirm that the output and the exit code change. Save the script in your Stage 1 project folder; it goes into Git in P2-V3.

## Lab walkthrough

The complete reference script, `lab-status.sh`, is in the lesson folder and passes `bash -n` (a syntax check). In a VirtualBox NAT VM the gateway is usually `10.0.2.2`, and it normally answers ping. Useful pieces: `df --output=pcent /` gives the root file system's usage, `ip route | awk '/default/ {print $3}'` gives the gateway, and `ping -c 1 -W 2 "$gw"` tries it once with a 2-second timeout. After stopping nginx, the nginx line should say FAIL and `echo $?` should print 1. Start nginx again with `sudo systemctl start nginx`.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
