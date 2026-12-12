# Scope: same-day PO requests for invoices

**Problem:** invoices without a PO number wait a median of 4 working days before the supplier is asked for one; all 9 late payments last quarter were such invoices.
**Sponsor:** Omar Haddad. **Users:** Ruth Mensah (AP), suppliers.

**In scope:** every 15 minutes, check new email in invoices@ for a PO number (PO-123456). If there isn't one, reply to the supplier the same day asking for it, tag the email for Ruth, and log it. Four-week pilot, all suppliers.
**Out of scope:** AI reading invoice contents; changes to the finance system; chasing the warehouse (Finance will raise PO discipline with the warehouse separately).
**Constraints:** the mailbox is the only interface; nothing leaves the company except the reply to the sender.

| measure (`measures.py`) | baseline | target |
|---|---|---|
| 1. days until the supplier is asked for a missing PO (median) | 4 | 0 (same day) |
| 2. days to approval for invoices without a PO (median) | 8 | 4 or fewer |
| 3. invoices paid late | 9 of 60 (15%) | half that rate (8% or less) |

**Assumption to test:** suppliers reply within 2 working days when asked the same day.
**Sign-off:** Omar Haddad; Ruth Mensah.
