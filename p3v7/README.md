# P3-V7 · Secrets and Credentials for Automation

**Stage 3: Automation Foundations** · Lesson 38 of 88

> A scheduled job's API token sat in its service file, where any user on the machine could read it. Move it into an encrypted credential that's opened only for each run, prove it's nowhere else, then rotate it.

## Goal

Find where secrets leak, see how a token in a unit file is exposed, store it encrypted with `systemd-creds`, decrypt it only for each run, prove it appears nowhere else, and rotate it.

## Before you start

- **Builds on:** P3-V5 (services), P3-V6 (the account sync), P1-V8 (users and permissions)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Move the script's credentials into a secret store and prove they never appear in logs.**

First, find the token as an ordinary user, both ways. Then store it encrypted and open it only for each run. Prove it isn't in any file, log or process environment. Then rotate it, and write down how long the automation was broken while you did.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `accounts-sync.first-try.service`, `accounts-sync.service`, `check-no-leaks.sh`, `new-hires.csv`, `README.md`, `roles.psd1`, `Sync-LabUsers.ps1`, `WORKSHEET.md`.

## Lab walkthrough

To store the token without typing it on a command line, read it from a file or prompt and pipe it into `systemd-creds encrypt` with `-` as the input. To prove it is gone, `sudo journalctl | grep -c "$TOKEN"` should print 0, and `sudo grep -rl "$TOKEN" /etc /opt /var/log /srv /home` should print nothing; pass the token to these checks through standard input or a file rather than the environment, as P3-V8's verify script learns the hard way.

`systemd-creds` may warn that its key file isn't on encrypted media; on a VM with a TPM, it can bind the credential to the TPM instead.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V6](../p3v6/) · [All lessons](../README.md) · [P3-V8 →](../p3v8/)
