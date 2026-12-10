# Lab: documentation and handover

Write a handover pack that lets another engineer support your automation, then test it with someone who didn't build it.

```bash
mmdc -i example_handover/architecture.mmd -o architecture.png -w 2000 -b white -c mermaid.json   # the architecture note's diagram
python prestart.py hr_export_tonight.csv                 # a normal night (with the lab's help desk and chat)
python prestart.py hr_export_renamed.csv --dry-run       # HR renamed a column: every row rejected
```

**The pack** (`example_handover/`)
- `README.md`: what it does and why, owner, sponsor, when it runs, code, state, log, accounts, personal data, and a diagram.
- `runbook.md`: run it, check it ran, and the failures that will happen, each with what to look at and what to do.
- `support.md`: who supports what and when, how changes are decided, when to stop it.
- `handover_test.md`: the second engineer's test, using only the pack, and what it changed.

**The handover test is the point.** Someone who didn't build it runs real scenarios with only the pack: a failed night, a changed export, "someone didn't get a ticket". In the video it found a missing runbook line, and a dry run that claimed HR had been told when nothing was sent.

To make a failed night in the lab: `curl -X POST localhost:8300/_lab/faults -H "content-type: application/json" -d '{"fail_next": 1}'`. People and data are fictional.
