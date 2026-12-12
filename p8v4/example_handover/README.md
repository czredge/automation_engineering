# Pre-start notice to IT: handover pack

**What it does:** every night, for each signed contract in the HR export (Warehouse only, during the pilot), it opens one pre-start ticket in the help desk and asks the hiring manager in the `#managers` chat channel for equipment and access.
**Why:** IT used to hear about new starters 2 working days before the start; laptops need 3 to 8 (see the scope).

| | |
|---|---|
| Owner | Lee Park, IT desk-side lead |
| Built by | the automation team; questions to #it-ops |
| Sponsor | Maya Okafor, Head of People |
| Runs | nightly at 01:30, `python prestart.py /exports/hr/new_starters.csv` |
| Code | `prestart.py`, `larkfield.py` (help desk and chat clients) |
| State | `prestart.db` (one row per starter: ticket, manager asked) |
| Log | `prestart.log` (JSON lines: ticket, asked manager, rejected, run summary) |
| Accounts | help desk client `helpdesk-staff`, scope `tickets:create` only; chat bot token. Both in the secrets folder, never in code. |
| Personal data | name, role, start date, manager. Nothing else is read or stored. |

## How it fits together
![architecture](architecture.png)

## Documents
- `runbook.md`: how to run it, check it, and fix what usually goes wrong
- `support.md`: who supports what, and when
