# P2-V3 · Git and Collaboration

Stage 2 · Automation and AI · lesson 15 of 88

*Every change to production should be reviewed and reversible. Make your first Git change the way engineering teams do it, from branch to reviewed pull request.*

**Book:** *Automation Engineering*, chapter P2-V3. The chapter explains the lesson and links to its video.

## Goal

Commit changes, read history and diffs, undo with revert, work on branches, merge through reviewed pull requests, and keep secrets out of repositories.

## Before you start

- **Builds on:** P2-V1 and P2-V2 (the scripts you will put in Git).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `lab-status.sh`
- `kev_report.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Submit a reviewed configuration change.**

Put your Stage 1 project and your scripts in a Git repository, with a README and a `.gitignore` that excludes secrets. Create a branch, change one setting, such as the disk limit in `lab-status.sh`, and commit it with a clear message.

Push it to a private GitHub repository and open a pull request. Ask a classmate or mentor to review it. Merge after approval, then show the history with `git log --graph`.

## Lab walkthrough

First-time Git users need `git config --global user.name` and `user.email` set. `git switch -c raise-disk-limit` creates and moves to the branch. GitHub needs a personal access token or an SSH key to push from the command line; its documentation covers both.

The lesson's run used Git 2.43 (Ubuntu 24.04's version) in a scratch repository holding `lab-status.sh` and `kev_report.py`; your commit IDs will differ, because IDs depend on content, author and time. Without a reviewer, review your own pull request the next day, and note that self-review is weaker than a second person.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
