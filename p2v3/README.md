# P2-V3 · Git and Collaboration

**Stage 2: Automation and AI** · Lesson 15 of 88

> Every change to production should be reviewed and reversible. Make your first Git change the way engineering teams do it, from branch to reviewed pull request.

## Goal

Commit changes, read history and diffs, undo with revert, work on branches, merge through reviewed pull requests, and keep secrets out of repositories.

## Before you start

- **Builds on:** P2-V1 and P2-V2 (the scripts you will put in Git)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Submit a reviewed configuration change.**

Put your Stage 1 project and your scripts in a Git repository, with a README and a `.gitignore` that excludes secrets. Create a branch, change one setting, such as the disk limit in `lab-status.sh`, and commit it with a clear message.

Push it to a private GitHub repository and open a pull request. Ask a classmate or mentor to review it. Merge after approval, then show the history with `git log --graph`.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

First-time Git users need `git config --global user.name` and `user.email` set. `git switch -c raise-disk-limit` creates and moves to the branch. GitHub needs a personal access token or an SSH key to push from the command line; its documentation covers both.

The lesson's run used Git 2.43 (Ubuntu 24.04's version) in a scratch repository holding `lab-status.sh` and `kev_report.py`; your commit IDs will differ, because IDs depend on content, author and time. Without a reviewer, review your own pull request the next day, and note that self-review is weaker than a second person.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V2](../p2v2/) · [All lessons](../README.md) · [P2-V4 →](../p2v4/)
