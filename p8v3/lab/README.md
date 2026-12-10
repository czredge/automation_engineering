# Lab: from proof of concept to production

A demo that works on two clean rows is not ready for real people. Find out what breaks, harden it, and decide whether to start a pilot.

```bash
python demo.py demo_export.csv         # the proof of concept: two clean rows, two tickets, two chat messages
python demo.py hr_export.csv           # tonight's real export: a ticket with no start date, and departments outside the pilot
python demo.py hr_export.csv && python count_prestart.py <last ticket before the runs>   # tomorrow night: everyone again
python check_ready.py demo.py          # the automated hardening checks: NO-GO
python prestart.py hr_export.csv       # the hardened version: pilot only, bad rows rejected and reported, once per starter
python prestart.py hr_export.csv       # run again: nothing new
python check_ready.py prestart.py      # GO, if the manual items are done too
```

**What the hardening covers** (`prestart.py`)
- **Idempotency:** a small state database records each starter's ticket and whether the manager was asked; chat posts carry an idempotency key.
- **Validation:** required fields, real dates, start after contract; bad rows are rejected and HR is told, once.
- **Pilot scope:** `PILOT_DEPARTMENTS` (Warehouse by default).
- **Logging:** every ticket, question and rejection in `prestart.log`, plus a summary line per run.
- **Least privilege and secrets:** a create-only help desk client and the chat bot token, both read from the lab's secrets folder.

**Demo vs production**: real data (blanks, other departments), running every night (duplicates), failure halfway (partial work), and someone other than you running it.

`example_pilot_plan.md` has the hardening checklist (automated and manual items) and the go/no-go decision. The scripts expect the lab's help desk (:8200) and chat (:8300, with a `managers` channel). People and data are fictional.
