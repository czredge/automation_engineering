# P8-V1 · Discovery: Finding the Real Problem

Stage 8 · Delivering Automation to the Business · Lesson 74 of 88

*A department asks for an AI chatbot because "IT onboarding is slow". Interview four people, draw the current process, then check every claim against their own data. The real problem turns out to be when IT hears about a new starter, and the chatbot wouldn't fix it.*

**Video:** this lesson's video is linked from chapter P8-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Interview a fictional department from a role-play brief, and write its current-state process map and its real problem.

## Before you start

**Builds on:** P3-V1 (measuring where time goes), P2-V8 (writing for decisions)

**Before you start:** Lab folder `p8v1` (includes four role cards and the starters export). Time: about 3–4 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`brief.md`](brief.md)
- [`current_state.mmd`](current_state.mmd)
- [`current_state_from_interviews.mmd`](current_state_from_interviews.mmd)
- [`example_notes.md`](example_notes.md)
- [`mermaid.json`](mermaid.json)
- [`questions.md`](questions.md)
- [`roles/jo-martin-warehouse-manager.md`](roles/jo-martin-warehouse-manager.md)
- [`roles/lee-park-desk-side-lead.md`](roles/lee-park-desk-side-lead.md)
- [`roles/maya-okafor-head-of-people.md`](roles/maya-okafor-head-of-people.md)
- [`roles/sam-reyes-hr-coordinator.md`](roles/sam-reyes-hr-coordinator.md)
- [`starters.csv`](starters.csv)
- [`timeline.py`](timeline.py)

## Steps

1. Read the brief, and write the request in one line. Is it a problem, or a solution? 
```
cat brief.md
```
2. Interview all four roles: the sponsor, the person who does the work, the team that receives it, and a customer of the process. A colleague plays each card and answers only what's asked; or give an AI chat one card at a time, and ask it to stay in role. Ask each to walk you through the last time, and write down quotes and numbers.
3. Draw the current-state map: a lane for each team, every step, and every wait. Any diagram tool works; to render the example's Mermaid map: 
```
mmdc -i current_state.mmd -o current_state.png -w 2400 -b white -c mermaid.json
```
4. Check every claim you can against the data, and mark each number in your notes "said" or "measured": 
```
python timeline.py starters.csv
```
5. List three pain points with numbers, and the constraints. Then write the real problem in one sentence, and say honestly whether the requested solution would fix it.

## You're done when

- [ ] You've interviewed all four roles, with quotes and numbers.
- [ ] Your map shows every team, step, and wait.
- [ ] Every number is marked "said" or "measured", and you've found the claims the data contradicts.
- [ ] The real problem is one sentence, with a number.

## If it doesn't work

- **Your role-player gives answers that aren't on the card.** Ask them, or the AI chat, to answer only what's asked, and only from the card.
- **`mmdc` isn't found.** It's the Mermaid CLI: `npm install -g @mermaid-js/mermaid-cli`, or paste the map into any Mermaid editor.

## About this kit

A department asks for a solution ("build us an AI chatbot"). Find the problem before anyone builds anything.

```bash
cat brief.md                                   # the request, and who to interview
ls roles/                                      # one card per person: a colleague plays each role (or use an AI chat, giving it only that card)
python timeline.py starters.csv                # check what people said against the People team's export
mmdc -i current_state.mmd -o current_state.png -w 2400 -b white -c mermaid.json   # render the process map (Mermaid CLI)
```

**Steps**
1. Interview the sponsor, the person who does the work, the team that receives it, and a customer of the process. Use `questions.md`. Write quotes and numbers.
2. Draw the current-state map from what you heard: who does what, in what order, where it waits.
3. Check every claim you can against data. Mark numbers as "said" or "measured".
4. Write the pain points (with numbers), the constraints, and one sentence for the real problem.

`example_notes.md` and `current_state.mmd` are one worked answer; write your own first.

**What the data showed here**: IT hears about a new starter 2 working days before the start (the offer was accepted 21 before); laptops were ready on day one for 14 of 40; 128 access tickets in the first week. The chatbot wouldn't change any of it.

The map files are Mermaid; `mmdc` is the Mermaid CLI (`npm install -g @mermaid-js/mermaid-cli`), or paste them into any Mermaid editor. All people, names and numbers are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v10](../p7v10/) · [All lessons](../README.md) · [p8v2 →](../p8v2/)
