# P1-V8 · Identity Fundamentals

Stage 1 · Systems Foundations · lesson 8 of 88

*Most breaches start with an account, not an exploit. Create users and groups, then verify that each one can do only what it should.*

**Book:** *Automation Engineering*, chapter P1-V8. The chapter explains the lesson and links to its video.

## Goal

Explain identities, authentication and authorization, read Linux account files, grant access through groups, manage service accounts, and say why directories matter.

## Before you start

- **Builds on:** P1-V2 (processes run as users), P1-V3 (permissions).
- **Time:** about 1.5 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Create accounts and verify appropriate access.**

Create a group called `webteam` and two users: `bob`, who is in the group, and `carol`, who isn't. Create a folder that only the `webteam` group can write to.

Test as each user with `sudo -u`: bob should be able to write, and carol should be denied. Record each command and result, and find your `sudo` commands in the auth log.

## Lab walkthrough

`sudo groupadd webteam`, then `sudo useradd -m -G webteam bob` and `sudo useradd -m carol`. Create the folder (for example `/srv/site`), give it to the group with `sudo chgrp webteam /srv/site`, and set `sudo chmod 770 /srv/site`, which gives the owner (root) and the group full access and nobody else any. `sudo -u bob touch /srv/site/test` should succeed, and the same command as carol should fail with "Permission denied". `id bob` shows his groups, a useful extra piece of evidence. `sudo grep sudo /var/log/auth.log` shows your commands.

Group membership applies to new sessions. `sudo -u` starts a fresh one, so it works at once; a user who is already logged in would need to log out and back in. Clean up afterwards with `userdel -r` and `groupdel`, or restore your snapshot.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
