# P2-V6 · Configuration Management

**Stage 2: Automation and AI** · Lesson 18 of 88

> Fixing servers one by one doesn't scale. Describe the state you want once, apply it with Ansible, and verify that it really happened.

## Goal

Explain desired state and configuration drift, write an Ansible inventory and playbook, prove idempotency, detect drift with check mode, and keep secrets out of playbooks.

## Before you start

- **Builds on:** P2-V3 (Git), P1-V8 (groups and permissions)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Apply and verify a server configuration.**

Install Ansible in your lab VM, and write an inventory and a playbook for `lab-web`. Run it twice, and record `changed=4`, then `changed=0`. Edit the home page by hand, find the drift with check and diff, and fix it with a normal run.

Prove the result with `curl`, and commit the playbook to your repository.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

The on-screen output is real: `site.yml` (in the lesson folder) was run with ansible-core 2.21. The recording environment had no systemd, so its handler printed a message instead of reloading nginx; the included playbook uses `ansible.builtin.service` with `state: reloaded`, which is correct for the lab VM.

`sudo apt install ansible` installs Ubuntu's version, and `pipx install ansible-core` a newer one; either works. If Ansible picks the wrong Python, set `ansible_python_interpreter=/usr/bin/python3` in the inventory. If your second run doesn't report `changed=0`, something else touched those files in between, such as the permission tests from P1-V8, which is itself a nice demonstration of drift.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V5](../p2v5/) · [All lessons](../README.md) · [P2-V7 →](../p2v7/)
