# P2-V3 · Git and Collaboration

Stage 2 · Automation and Ai · Lesson 15 of 88

*Every change to production should be reviewed and reversible. Make your first Git change the way engineering teams do it, from branch to reviewed pull request.*

**Video:** this lesson's video is linked from chapter P2-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Submit a reviewed configuration change.

## Before you start

**Builds on:** P2-V1 and P2-V2 (the scripts you will put in Git)

**Before you start:** Lab folder `p2v3`. Time: about 2–3 hours.

## Files

No files: this lab uses your own practice lab.

## Steps

1. First time only: `git config --global user.name "Your Name"` and `git config --global user.email you@example.com`.
2. Put your Stage 1 project and scripts in a repository, with a `README.md` and a `.gitignore`:
 
```
cd ~/stage1-project && git init
printf '.env\n*.key\nsecrets/\n' > .gitignore
git add . && git commit -m "Add Stage 1 project and lab scripts"
```
3. Make a change on a branch:
 
```
git switch -c raise-disk-limit
# edit the disk limit in lab-status.sh
git commit -am "lab-status: warn at 85% disk instead of 90%"
```
4. Create a private repository on GitHub, add it as a remote, and push both branches. GitHub needs a personal access token or an SSH key.
5. Open a pull request, and ask a classmate or mentor to review it. Merge after approval.
6. Show the history: `git log --oneline --graph`.

## You're done when

- [ ] Your repository has a README and a `.gitignore` that excludes secrets.
- [ ] A pull request was reviewed and merged.
- [ ] `git log --graph` shows the branch and the merge.

## If it doesn't work

- **Push asks for a password and fails.** GitHub no longer accepts passwords for Git. Use a personal access token or an SSH key.
- **No reviewer available.** Review your own pull request the next day, and note that self-review is weaker than a second person.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v2](../p2v2/) · [All lessons](../README.md) · [p2v4 →](../p2v4/)
