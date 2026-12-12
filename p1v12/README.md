# P1-V12 · Stage 1 Project: Build, Break, Restore

Stage 1 · Systems Foundations · Lesson 12 of 88

*Your first portfolio project: a small scheduled job in your practice lab that posts a ticket summary to chat. Break it on purpose, troubleshoot it layer by layer, restore it with evidence, and explain every step of one run.*

**Video:** this lesson's video is linked from chapter P1-V12 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build a small scheduled automation, cause one controlled failure, find the cause with evidence, restore it, and explain exactly what happens in one run.

## Before you start

**Builds on:** All of Stage 1, especially P1-V3 (services), P1-V4 (the lab), P1-V7 (troubleshooting), P1-V8 (service accounts)

**Before you start:** Lab folder `p1v12`. Time: about 6–10 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`install.sh`](install.sh)
- [`ticket-digest.service`](ticket-digest.service)
- [`ticket-digest.timer`](ticket-digest.timer)
- [`ticket_digest.py`](ticket_digest.py)

## Steps

**Build**

1. With the practice lab's services running (`docker compose up -d` in `~/practice-lab`), install the job, run it once, and read its result: 
```
sudo LAB=~/practice-lab ./install.sh     # a 'digest' system account, credentials in /etc/ticket-digest, an hourly timer
sudo systemctl start ticket-digest.service && journalctl -u ticket-digest.service -n 3 -o cat
```
2. Record a baseline: a backup and the hashes. Then take a snapshot called `project-baseline`. 
```
sudo tar -czf /root/digest-baseline.tgz /etc/ticket-digest /opt/ticket-digest /etc/systemd/system/ticket-digest.*
sudo sha256sum /opt/ticket-digest/ticket_digest.py /etc/ticket-digest/digest.env | sudo tee /root/digest-baseline.sha256
```
3. Write your build notes (every command, what it did, what you saw), a dependency list, and a diagram of one run.

**Break, troubleshoot, restore**

1. Write a change plan first: what you'll change, what you expect, and how to undo it. Then cause one failure. The lesson's: `chmod 600` on the credentials file, so the `digest` account can't read it. Other ideas: a wrong URL in `digest.env`, the help desk container stopped, a typo in the timer.
2. Troubleshoot it as if you didn't know the cause, one layer at a time, and record each check and its result: is the timer active? What was the last result? What does the journal say? Are the services reachable? Can the job's account read what it needs (`sudo -u digest test -r <file>`)?
3. Restore: fix the cause, restore from the tar backup, or roll back the snapshot, and say which and why. Verify: the service result is `success`, the message is in chat, and `sudo sha256sum -c /root/digest-baseline.sha256` passes. Time the outage, and say how long it would have gone unnoticed.

**Explain and hand in**

1. Explain one run: timer → service (as `digest`) → its credentials → the help desk on 127.0.0.1:8200 → token and tickets → the chat on 127.0.0.1:8300, and where each step leaves evidence: `list-timers`, the journal, file permissions, the services' logs, the chat.
2. Package everything in one folder with a README: the diagram, the build notes, the recovery evidence with timings, and the troubleshooting explanation (symptom, checks, cause, fix, verification). Use the six questions in the folder's worksheet to check it before you hand it in.

## You're done when

- [ ] The job ran once, its message is in chat, and you have the backup, the hashes, and the `project-baseline` snapshot.
- [ ] Your troubleshooting notes show each check and its result, from symptom to cause.
- [ ] The job works again, with evidence, and you've timed the outage.
- [ ] Your hand-in has fictional names and lab addresses only, and no password or token, not even a lab one.

## If it doesn't work

- **The journal shows `PermissionError` on the credentials file.** The `digest` account can't read it. It must be mode 640, owned by `root:digest`, as `install.sh` sets it.
- **`install.sh` can't find the lab's credentials.** It reads them from the practice lab folder. Run it with `LAB=~/practice-lab`, the folder you set up in P1-V4.

## About this kit

Your first portfolio project. In the practice lab from the last module, build a small scheduled automation, break it on purpose, restore it with evidence, and explain every step of one run.

**The job:** `ticket_digest.py` runs every hour (a systemd timer), reads the open tickets from the lab help desk with a read-only account, and posts a one-line summary to the team chat.

```bash
# inside the lab VM, with the practice lab's services running (docker compose up -d)
sudo LAB=~/practice-lab ./install.sh                     # a 'digest' system account, credentials in /etc/ticket-digest (640 root:digest), an hourly timer
sudo systemctl start ticket-digest.service && journalctl -u ticket-digest.service -n 3 -o cat
sudo tar -czf /root/digest-baseline.tgz /etc/ticket-digest /opt/ticket-digest /etc/systemd/system/ticket-digest.*
sudo sha256sum /opt/ticket-digest/ticket_digest.py /etc/ticket-digest/digest.env | sudo tee /root/digest-baseline.sha256
# then take a snapshot called project-baseline
```

**Break it (one controlled failure, planned and written down first).** In the video: `chmod 600` on the credentials file, so the `digest` account can't read it: `PermissionError`. Other ideas: a wrong URL in `digest.env`, the help desk container stopped, a typo in the timer, a deleted script.

**Troubleshoot it like you don't know the cause**, one layer at a time: is the timer active? what was the last result? what does the journal say? are the services reachable? can the job's account read what it needs? Record each check and its result.

**Restore and verify:** fix the cause, restore from the tar backup, or roll back the snapshot; say which and why. Evidence: the service result is `success`, the message is in chat, `sha256sum -c` passes. Time the outage, and say how long it would have gone unnoticed.

**Explain one run:** timer → service (as `digest`) → reads its credentials → 127.0.0.1:8200 → help desk token, tickets → 127.0.0.1:8300 → chat message, and where each step leaves evidence (list-timers, the journal, file permissions, the services' logs, the chat).

**Hand in:** an architecture diagram, build notes, recovery evidence (commands, output, timings), and a troubleshooting explanation (symptom, checks, cause, fix, verification). Fictional data only; no secrets in your hand-in.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p1v11](../p1v11/) · [All lessons](../README.md) · [p2v1 →](../p2v1/)
