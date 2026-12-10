# Scope: access requests, same day

**Problem:** access takes a median of 3.5 working days: a day to work out the group (22 of 70 needed a question back), and 2 days waiting for the group owner by email.

**In scope:** an assistant reads each new access request ticket, works out who needs which group (a model, structured output), checks it against the
directory (read-only, through an MCP server), and sends the change to the group owner for approval in chat. Only after approval does the approval
service add the person to the group, with a narrowly scoped account, and resolve the ticket. Pilot: four weeks, groups sales, finance, warehouse and vpn-users.
**Out of scope:** an AI with directory admin rights; the it and managers groups; removing access; a new request form.

| measure | baseline | target |
|---|---|---|
| 1. request to access, median working days | 3.5 | 1 or less |
| 2. requests needing a "which group?" question | 22 of 70 (31%) | 10% or less |
| 3. changes made without the group owner's approval | (not tracked) | 0 |

**Sign-off:** Hannah Lind (sponsor), Dana Kim (security), Lee Park (IT desk-side).
