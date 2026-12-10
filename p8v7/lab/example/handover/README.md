# Same-day PO requests: handover pack

**What it does:** every 15 minutes it reads new email in invoices@larkfield.example. If an invoice has no PO number, it replies to the supplier asking for one, and tags the email `po-requested` for accounts payable; otherwise it tags it `po-found`.
**Why:** invoices without a PO waited a median of 4 working days before anyone asked; all 9 late payments last quarter were those invoices.

| | |
|---|---|
| Owner | Finance systems (Ruth Mensah for the process, IT desk-side for the job) |
| Sponsor | Omar Haddad, Head of Finance |
| Runs | every 15 minutes, `python po_check.py` |
| Reads / sends | the invoices@ mailbox (Mailpit API in the lab); replies from ap@larkfield.example |
| State | `po_check.db` (one row per email checked) |
| Log | `po_check.log` (invoice, sender, outcome, PO found) |
| Data | supplier email address, invoice number, PO number. Nothing is stored outside the company. |
