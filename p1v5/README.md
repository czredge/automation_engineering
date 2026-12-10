# P1-V5 · Storage and Recovery

Stage 1 · Systems Foundations · lesson 5 of 88

*A snapshot saved you once, so it's a backup, right? Not quite. Restore a deleted folder and learn why snapshots alone will fail you.*

**Book:** *Automation Engineering*, chapter P1-V5. The chapter explains the lesson and links to its video.

## Goal

Explain disks, partitions and file systems, what deleting a file really does, the difference between NAS and SAN, how real backups work, and how to prove a restore.

## Before you start

- **Builds on:** P1-V4 (snapshots).
- **Time:** about 1.5 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Restore a deleted file, and explain why a snapshot alone is not a backup strategy.**

Inside your lab VM, create a test folder and record its file hashes with `sha256sum`. Back it up with `tar` to a separate location, then delete the original. Restore from the archive and check the hashes: they should all match.

Then explain, in your notes, why your VM snapshot alone isn't a backup strategy.

## Lab walkthrough

One way to do it: `sha256sum testdir/* > before.txt`, then `tar czf /backup/testdir.tar.gz testdir`, then `rm -r testdir`. Restore with `tar xzf /backup/testdir.tar.gz`, then run `sha256sum -c before.txt`, which prints `OK` for each matching file. Use `time` in front of the restore command to measure how long it takes.

A `/backup` folder on the same virtual disk is fine for practicing the commands. To make the "separate location" real, add a second virtual disk to the VM and back up to that instead.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
