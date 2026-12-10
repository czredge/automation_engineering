# P1-V5 · Storage and Recovery

**Stage 1: Systems Foundations** · Lesson 5 of 88

> A snapshot saved you once, so it's a backup, right? Not quite. Restore a deleted folder and learn why snapshots alone will fail you.

## Goal

Explain disks, partitions and file systems, what deleting a file really does, the difference between NAS and SAN, how real backups work, and how to prove a restore.

## Before you start

- **Builds on:** P1-V4 (snapshots)
- **Time:** about 1.5 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Restore a deleted file, and explain why a snapshot alone is not a backup strategy.**

Inside your lab VM, create a test folder and record its file hashes with `sha256sum`. Back it up with `tar` to a separate location, then delete the original. Restore from the archive and check the hashes: they should all match.

Then explain, in your notes, why your VM snapshot alone isn't a backup strategy.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

One way to do it: `sha256sum testdir/* > before.txt`, then `tar czf /backup/testdir.tar.gz testdir`, then `rm -r testdir`. Restore with `tar xzf /backup/testdir.tar.gz`, then run `sha256sum -c before.txt`, which prints `OK` for each matching file. Use `time` in front of the restore command to measure how long it takes.

A `/backup` folder on the same virtual disk is fine for practicing the commands. To make the "separate location" real, add a second virtual disk to the VM and back up to that instead.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P1-V4](../p1v4/) · [All lessons](../README.md) · [P1-V6 →](../p1v6/)
