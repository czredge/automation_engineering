# Lab: error workflows and alerting

Breaks the ticket-to-chat workflow on purpose, then makes failures alert a person and recovers the failed runs.

```bash
# break chat for the next 3 calls (lab-only endpoint), then create an urgent ticket
curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 3, "status": 503}'
python new_ticket.py 'Wrapping machine stopped, line 2' urgent; sleep 9; python executions.py 1    # who was told?

python build_errors.py 'Ticket to chat' 'Laptop request'   # an alert workflow, used by both
# activate 'Workflow errors' in the editor (or POST /workflows/<id>/activate): an inactive error workflow is never run
curl -s -X POST localhost:8300/_lab/faults -H 'Content-Type: application/json' -d '{"fail_next": 4, "status": 503}'
python new_ticket.py 'Freezer 3 temperature rising' urgent; sleep 12; python mail.py 1

python failed.py                        # failed runs, and whether they've been retried
python retry.py <execution id>          # needs an API key with the execution:retry scope
```

| File | What it is |
|---|---|
| `build_errors.py`, `workflow-errors.json` | the alert workflow (Error Trigger → chat, continue on failure → email the owner) and the setting that points other workflows at it |
| `failed.py`, `retry.py`, `executions.py` | find failed runs and retry them through n8n's API |
| `mail.py`, `new_ticket.py`, `n8n_api.py` | helpers |
| `WORKSHEET.md` | the task |

All tickets and people are fictional.
