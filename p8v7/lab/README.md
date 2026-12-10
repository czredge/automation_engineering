# Project: deliver for a client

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
