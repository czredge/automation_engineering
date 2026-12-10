# Pilot plan: new-starter notice to IT

**What:** `prestart.py`, run nightly on the HR export. Warehouse only. Four weeks.
**Measures** (from the scope, `measures.py`): laptop ready on day one (35% → 80%), IT notice (2 → 8 working days), first-week access tickets (3.2 → 1.0).
**Stop the pilot if:** a pre-start ticket goes to the wrong manager, personal data appears anywhere outside the help desk and chat, or the nightly run fails twice in a row.

## Hardening checklist
| item | how it's shown | status |
|---|---|---|
| Safe to run again: one ticket per starter | check_ready.py | done |
| Bad rows rejected and reported to HR, not ticketed | check_ready.py | done |
| Pilot departments only (PILOT_DEPARTMENTS) | check_ready.py | done |
| No secrets in code; least-privilege accounts (tickets:create, chat bot) | check_ready.py, Stage 6 review | done |
| Every action in prestart.log | check_ready.py | done |
| Alert if the nightly run doesn't happen (monitor heartbeat) | add to the monitor | to do before go-live |
| Off switch: remove the nightly job; nothing else depends on it | tested | done |
| Owner named, support contact in the runbook | Lee Park owns it; runbook next | to do before go-live |
| Sponsor and HR agree to the pilot | Maya, Sam | done |

## Go/no-go: start the pilot?
**Decision: GO**, from Monday, with two conditions: the missed-run alert and the runbook are done by Friday.
Decided by: Maya Okafor (sponsor) and Lee Park (IT desk-side). Review: after four weeks, with the three measures.
