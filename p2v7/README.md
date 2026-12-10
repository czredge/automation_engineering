# P2-V7 · Infrastructure as Code

Stage 2 · Automation and AI · lesson 19 of 88

*What if you could rebuild your whole lab from one file? Provision a small environment with infrastructure as code, and read the plan before anything changes.*

**Book:** *Automation Engineering*, chapter P2-V7. The chapter explains the lesson and links to its video.

## Goal

Describe infrastructure in code, read a plan's create, update and replace markers, apply changes and understand state, find drift, and review infrastructure changes safely.

## Before you start

- **Builds on:** P2-V6 (desired state, idempotency), P1-V10 (cloud resources).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `main.tf`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Provision a small lab environment.**

Install Terraform or OpenTofu in your lab VM, and write the configuration from the lesson. Run `init` and `plan`, review the plan, then apply it and confirm the files exist.

Change the web port, read the replacement in the plan, and apply. Then delete a file and let the plan find it. Destroy everything at the end. Commit the configuration, and add the state files to `.gitignore`.

## Lab walkthrough

The on-screen output is real, captured with OpenTofu 1.8.8 and the `hashicorp/local` 2.5.2 provider: the first plan (including the default `file_permission = "0777"`), apply, `state list`, the no-changes plan, the `web_port=8081` replacement, the `0777` to `0644` replacement, the drift after deleting a file, and destroy. `main.tf` in the lesson folder passes `tofu fmt -check` and `tofu validate`. Terraform prints the same output with its own name in place of OpenTofu's, and the configuration works unchanged with either.

Run `destroy` before deleting the folder, so that state and resources stay in step.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
