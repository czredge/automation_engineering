# P8-V7 · Stage 8 Project: Deliver for a Client

Stage 8 · Delivering Automation to the Business · Lesson 80 of 88

*Finance asks for AI to read their invoices. Discovery finds the real problem in ten minutes of questions and one data file: invoices without a PO number wait four days before anyone asks. Scope it, build a small job that asks the same day, hand it over, train the user, and report the pilot's results against the baseline.*

**Video:** this lesson's video is linked from chapter P8-V7 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Run a full client-style delivery for a fictional department, from discovery to a value report.

## Before you start

**Builds on:** All of Stage 8

**Before you start:** Lab folder `p8v7`. Time: about 15–20 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`brief.md`](brief.md)
- [`check_delivery.py`](check_delivery.py)
- [`example/handover/README.md`](example/handover/README.md)
- [`example/handover/handover_test.md`](example/handover/handover_test.md)
- [`example/handover/runbook.md`](example/handover/runbook.md)
- [`example/handover/support.md`](example/handover/support.md)
- [`example/notes.md`](example/notes.md)
- [`example/scope.md`](example/scope.md)
- [`example/user_guide.md`](example/user_guide.md)
- [`example/value_report.md`](example/value_report.md)
- [`invoice_times.py`](invoice_times.py)
- [`invoices.csv`](invoices.csv)
- [`last_reply.py`](last_reply.py)
- [`measures.py`](measures.py)
- [`pilot_invoices.csv`](pilot_invoices.csv)
- [`po_check.py`](po_check.py)
- [`roles/karin-holm-supplier.md`](roles/karin-holm-supplier.md)
- [`roles/omar-haddad-head-of-finance.md`](roles/omar-haddad-head-of-finance.md)
- [`roles/ruth-mensah-ap-clerk.md`](roles/ruth-mensah-ap-clerk.md)
- [`send_invoices.py`](send_invoices.py)
- [`send_one.py`](send_one.py)

## Steps

1. Discovery: read the brief, interview the three roles, check every claim against the invoices, and write the real problem in one sentence: 
```
cat brief.md; ls roles/
python invoice_times.py invoices.csv
```
2. Scope: one page, three measures as code with baselines and targets, and what's out of scope.
3. Build it, and run it on real-looking data with a dry run first. Then for real, and again: nothing should happen twice. 
```
python send_invoices.py            # stands in for suppliers: five invoice emails
python po_check.py --dry-run
python po_check.py
python last_reply.py               # the email a supplier gets
```
4. Handover: a README, a runbook, and a support model. Someone else fixes a real problem using only the pack.
5. Adoption: a one-page guide for the person whose work changes.
6. Value: measure the pilot against the baseline, explain every miss and caveat, and end with the ask. Then run the delivery check: 
```
python measures.py invoices.csv "last quarter" && python measures.py pilot_invoices.csv "pilot"
python check_delivery.py
```

## You're done when

- [ ] Your solution solves the problem you found, not the one first asked for.
- [ ] Its measures are met, or honestly explained.
- [ ] Another engineer took over a real problem using only your pack.
- [ ] You've handed in the interview notes, scope, solution, handover pack, user guide, value report, and `check_delivery.py` output.

## If it doesn't work

- **The job asks a supplier for a PO number they already gave.** The pattern is too narrow for how people write it ("PO 204388", "P.O. 204611"). Widen it, and test with a dry run first.
- **A rerun emails the same supplier again.** The job must remember what it asked. Make it safe to run again before the pilot.

## About this kit

A full client-style delivery for a fictional Finance team, from a solution-first request to a value report.

```bash
cat brief.md; ls roles/                        # the request ("AI to read invoices") and the people to interview
python invoice_times.py invoices.csv           # discovery: check what they said against last quarter's invoices
python send_invoices.py                        # stands in for suppliers: five invoice emails to invoices@ (the lab's Mailpit)
python po_check.py --dry-run                   # what it would do; then without --dry-run; run it again: nothing twice
python last_reply.py                           # the email a supplier gets
python measures.py invoices.csv "last quarter" && python measures.py pilot_invoices.csv "pilot"
python check_delivery.py                       # the three ways the project is judged
```

**The story:** Finance asked for AI to read invoices. Reading takes two minutes; the real problem is that invoices without a PO number wait a median of 4 working days before anyone asks the supplier, and every late payment was one of those. The solution is a small job that asks the supplier the same day.

**Found along the way** (kept in the video): a dry run would have asked Ridge Uniforms for a PO they'd written as "PO 204388"; in the handover test, Pine Office's "P.O. 204611" was missed and the pattern widened from the runbook.

**Deliverables** (worked answers in `example/`): interview notes, scope, the solution (`po_check.py`), a handover pack, a user guide, and a value report.
**Judged on:** solves the stated problem; success measures met or honestly explained; another engineer could take it over.

The invoices, pilot data, people and suppliers are fictional; the emails go only to the lab's Mailpit (SMTP 1025, web 8025).

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p8v6](../p8v6/) · [All lessons](../README.md) · [capstone →](../capstone/)
