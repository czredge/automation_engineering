# P2-V1 · Command-Line Scripting

**Stage 2: Automation and AI** · Lesson 13 of 88

> Stop checking servers by hand. Write a script that reports service, disk and network health in one run, and tells a scheduler whether everything passed.

## Goal

Write a Bash script with variables, conditions, loops, exit codes and deliberate error handling, and recognize the same ideas in PowerShell.

## Before you start

- **Builds on:** P1-V3 (services), P1-V6 (gateway), P1-V7 (checks in order)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Collect service, disk, and network status.**

Write `lab-status.sh` in your lab VM. Check at least two services, disk usage on the root file system, and whether the default gateway responds. Print one clear line per check, and exit with zero if everything passed or one if anything failed.

Test both paths: run it normally, then stop nginx and run it again. Confirm that the output and the exit code change. Save the script in your Stage 1 project folder; it goes into Git in P2-V3.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

The complete reference script, `lab-status.sh`, is in the lesson folder and passes `bash -n` (a syntax check). In a VirtualBox NAT VM the gateway is usually `10.0.2.2`, and it normally answers ping. Useful pieces: `df --output=pcent /` gives the root file system's usage, `ip route | awk '/default/ {print $3}'` gives the gateway, and `ping -c 1 -W 2 "$gw"` tries it once with a 2-second timeout. After stopping nginx, the nginx line should say FAIL and `echo $?` should print 1. Start nginx again with `sudo systemctl start nginx`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P1-V12](../p1v12/) · [All lessons](../README.md) · [P2-V2 →](../p2v2/)
