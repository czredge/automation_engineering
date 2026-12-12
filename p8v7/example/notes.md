# Discovery notes: accounts payable

**Request:** "AI to read invoices". Reading takes Ruth two minutes an invoice: **not** the problem.

**What people said**
- Omar: 9 invoices paid late last quarter; wants on-time payment and no Friday evenings for Ruth.
- Ruth: a third arrive without a PO number; she chases them **once a week, on Friday**, by copy-pasted email. "Came in Tuesday, emailed Friday, reply next Wednesday."
- Karin (supplier): the warehouse orders by phone without a PO; "if you told us the same day, we'd ask straight away".

**Measured** (invoices.csv, 60 invoices): 22 without a PO (37%). Median days to approval: 1.5 with a PO, **8 without**.
Median **4 working days** before the supplier is even asked. **All 9 late payments had no PO.**

**Current state:** invoice email → invoices@ mailbox → Ruth reads it → PO? yes: approve (1-2 days) · no: **waits for Friday** → chase → supplier asks the warehouse → reply → approve → payment run.

**The real problem:** invoices without a PO wait a median of 4 working days before anyone asks for one, and those are the invoices paid late.
AI reading the invoice wouldn't change that.

**Constraints:** shared mailbox only (no finance system changes this year); supplier data stays inside the company.
