# Runbook: same-day PO requests

**Run by hand:** `python po_check.py --dry-run` shows what it would do; `python po_check.py` does it. Safe to repeat: each email is checked once.
**Check it ran:** `tail -3 po_check.log`.

## "A supplier was asked for a PO, but they'd sent one"
1. `grep <invoice number> po_check.log`, then read the email: how did they write the PO?
2. Add that format to `PO` in `po_check.py`, test with `--dry-run`, and apologize to the supplier (Ruth has a template).

## The mail server was unavailable (an error and a traceback)
Run it again when the mailbox is back. Emails already checked are skipped; nothing is sent twice.

## Stop it
Remove the 15-minute job. Ruth goes back to chasing by hand; nothing else depends on it.
