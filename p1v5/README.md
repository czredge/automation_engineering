# P1-V5 · Storage and Recovery

Stage 1 · Systems Foundations · Lesson 5 of 88

*A snapshot saved you once, so it's a backup, right? Not quite. Restore a deleted folder and learn why snapshots alone will fail you.*

**Video:** this lesson's video is linked from chapter P1-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Restore a deleted folder, prove it with hashes, and explain why a snapshot alone isn't a backup strategy.

## Before you start

**Builds on:** P1-V4 (snapshots)

**Before you start:** Lab folder `p1v5`. Time: about 1.5 hours.

## Files

No files: this lab uses your own practice lab.

## Steps

1. Create a test folder with three files:
 
```
mkdir -p ~/restore-test && cd ~/restore-test
for i in 1 2 3; do echo "test file $i" > file$i.txt; done
```
2. Record their hashes: `sha256sum file*.txt | tee ~/hashes-before.txt`
3. Back the folder up to a separate location:
 
```
sudo mkdir -p /backup
sudo tar -czf /backup/restore-test.tar.gz -C ~ restore-test
tar -tzf /backup/restore-test.tar.gz      # list what's inside
```
4. Delete the original: `cd ~ && rm -rf ~/restore-test`. Confirm it's gone with `ls ~/restore-test`.
5. Restore and time it: `time tar -xzf /backup/restore-test.tar.gz -C ~`
6. Prove the restore:
 
```
$ cd ~/restore-test && sha256sum -c ~/hashes-before.txt
file1.txt: OK
file2.txt: OK
file3.txt: OK
```
7. In your notes, explain in three or four sentences why your VM snapshot alone isn't a backup strategy.

Optional: add a second virtual disk to the VM and use it for `/backup`. That makes the separate location real.

## You're done when

- [ ] Every file reports `OK` against the original hashes.
- [ ] You've recorded how long the restore took.
- [ ] Your notes explain why a snapshot isn't a backup.

## If it doesn't work

- **`sha256sum: hashes-before.txt: No such file`.** Use the full path `~/hashes-before.txt`, and run the check inside `~/restore-test`.
- **A file reports `FAILED`.** The restored file differs. Check that you restored the right archive, and that you didn't edit the files after hashing.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p1v4](../p1v4/) · [All lessons](../README.md) · [p1v6 →](../p1v6/)
