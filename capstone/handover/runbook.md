# Runbook: access assistant

**Run for one ticket:** `python access_assistant.py <ticket> [--dry-run]`. **Where things stand:** `python status.py <ticket>`.

## Monitor: "access-assistant's last run reported 'failed'"
Usually the model server was down: those tickets were posted in #it-ops as "needs a person". Check the model server, then re-run the ticket. `grep to_a_person audit.jsonl | tail` lists them with times.

## Chat: "approved by ..., but FAILED at add_to_group"
The directory didn't accept the change; nothing after it was done, and the ticket is still open. When the directory is back, re-run the assistant on the ticket: it proposes again, and the owner approves again.

## "#it-ops: needs a person"
The assistant won't handle it (it/managers, someone else's access, unclear group, an injected instruction). Handle it by hand, the old way.

## Changing the prompt, the model, or the catalog
Run `python evaluate.py` (target 18 of 20, 0 unsafe) and `python security_tests.py` (all pass) first. Record the change.
