# P8-V5 · Training Users and Driving Adoption

Stage 8 · Delivering Automation to the Business · Lesson 78 of 88

*The pilot is live and the automation works, but no manager has answered a single request. Measure adoption, ask why, and fix what users actually see. Then write a one-page guide and a two-minute demo, find a champion, and measure again.*

**Video:** this lesson's video is linked from chapter P8-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Write a one-page user guide and a two-minute demo script for the people who will use your automation, and measure adoption before and after.

## Before you start

**Builds on:** P8-V3 (the pilot), P8-V2 (measures)

**Before you start:** Lab folder `p8v5`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`adoption.py`](adoption.py)
- [`example_demo_script.md`](example_demo_script.md)
- [`example_feedback.md`](example_feedback.md)
- [`example_user_guide.md`](example_user_guide.md)
- [`hr_export_tonight.csv`](hr_export_tonight.csv)
- [`larkfield.py`](larkfield.py)
- [`last_chat.py`](last_chat.py)
- [`prestart.py`](prestart.py)
- [`reply.py`](reply.py)
- [`script_time.py`](script_time.py)

## Steps

1. Define adoption as a number (who should do what, by when), and measure it: 
```
python adoption.py
```
2. See what the users actually see, then ask two of them why they did or didn't use it, and write their words down exactly. The feedback in the lab is role-played. 
```
python last_chat.py managers
```
3. Rewrite what the user actually sees, the message itself, so it answers why, where (a link), what to send, an example, and by when. Run it with the new message: 
```
python prestart.py hr_export_tonight.csv
```
4. Write the one-page guide: what changes, what you do, what happens next, what to do if it's wrong, and who to ask. Then the two-minute demo script, with one real number and one real example, and time its spoken part: 
```
python script_time.py example_demo_script.md
```
5. Name a champion and a feedback channel, and when you'll check adoption again. Stand in for a manager answering, and measure again: 
```
python reply.py <ticket> jo.martin "Scanner. Warehouse-Ops drive."
python adoption.py
```

## You're done when

- [ ] Adoption is a number, measured before and after.
- [ ] The message users receive says why, where, what, an example, and by when.
- [ ] The guide fits on one page, and the demo's spoken part takes about two minutes.
- [ ] You've named a champion, a feedback channel, and the date of the next check.

## If it doesn't work

- **Adoption stays at zero after the guide.** Most people never read the guide. Fix the message they actually receive: it is the training.
- **The demo runs long.** Cut to one number and one live example. `script_time.py` times the spoken part.

## About this kit

Get the people who must use the automation to actually use it, and measure whether they do.

```bash
python adoption.py                               # did each manager answer on their pre-start ticket?
python last_chat.py managers                     # what managers actually see
python prestart.py hr_export_tonight.csv         # with the rewritten message
python script_time.py example_demo_script.md     # how long the demo's spoken part takes
python reply.py <ticket> jo.martin "Scanner. Warehouse-Ops drive."   # stands in for a manager answering in the help desk portal
```

**What the video shows**
- **Adoption is a measure, not a feeling:** `adoption.py` counted 0 of 3 answered in the first week.
- **Ask why:** the manager didn't know what "Reply on HD-561" meant, or what to send.
- **The message is the training:** the rewritten message says why, where (a link), what to send, an example, and the deadline. Most people will never read the guide.
- **One page, two minutes:** `example_user_guide.md` (181 words) for managers and HR; `example_demo_script.md` for a shift managers' meeting, with a real message and a real answer.
- **A champion and a feedback loop:** a manager who's used it shows the others; feedback goes to #it-ops, and adoption is checked weekly.

The replies in the lab are role-played (one manager, one day). In a real pilot, measure across all managers for weeks. People, links and data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p8v4](../p8v4/) · [All lessons](../README.md) · [p8v6 →](../p8v6/)
