# P2-V6 · Configuration Management

Stage 2 · Automation and AI · lesson 18 of 88

*Fixing servers one by one doesn't scale. Describe the state you want once, apply it with Ansible, and verify that it really happened.*

**Book:** *Automation Engineering*, chapter P2-V6. The chapter explains the lesson and links to its video.

## Goal

Explain desired state and configuration drift, write an Ansible inventory and playbook, prove idempotency, detect drift with check mode, and keep secrets out of playbooks.

## Before you start

- **Builds on:** P2-V3 (Git), P1-V8 (groups and permissions).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `site.yml`
- `ansible.builtin.service`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Apply and verify a server configuration.**

Install Ansible in your lab VM, and write an inventory and a playbook for `lab-web`. Run it twice, and record `changed=4`, then `changed=0`. Edit the home page by hand, find the drift with check and diff, and fix it with a normal run.

Prove the result with `curl`, and commit the playbook to your repository.

## Lab walkthrough

The on-screen output is real: `site.yml` (in the lesson folder) was run with ansible-core 2.21. The recording environment had no systemd, so its handler printed a message instead of reloading nginx; the included playbook uses `ansible.builtin.service` with `state: reloaded`, which is correct for the lab VM.

`sudo apt install ansible` installs Ubuntu's version, and `pipx install ansible-core` a newer one; either works. If Ansible picks the wrong Python, set `ansible_python_interpreter=/usr/bin/python3` in the inventory. If your second run doesn't report `changed=0`, something else touched those files in between, such as the permission tests from P1-V8, which is itself a nice demonstration of drift.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
