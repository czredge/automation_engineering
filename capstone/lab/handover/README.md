# Access assistant: handover pack

**What it does:** every 15 minutes, for each new access-request ticket, it works out who needs which group (a model), checks the directory, and asks the group's owner to approve in chat. Only the approval service changes anything, after approval.
**Why:** access took a median of 3.5 working days; the change itself takes a minute (see the scope).

| | |
|---|---|
| Owner | IT desk-side (Lee Park); security sign-off: Dana Kim; sponsor: Hannah Lind |
| Code | `access_assistant.py`, `larkfield_mcp.py` (read-only MCP server: help desk + directory), approval service (`approvals.py`, `tools.py`) |
| Accounts | help desk `report-bot` (read); directory `svc-access-read` (users:read); approval service: directory `svc-access` (add to sales, finance, warehouse, vpn-users only), help desk `ai-assistant` (update) |
| Groups | `catalog.json`: what each gives, who owns it, whether it can be requested; it and managers never |
| Logs | `audit.jsonl` (every step); approvals.db (who decided, when); the directory's own log (who asked, who approved, why) |
| Monitoring | heartbeat `access-assistant`: alert on a failed run or an hour of silence, in #it-ops and by email |
| Model | lab: a scripted stand-in. Production: set MODEL_URL and MODEL, then run `evaluate.py` and `security_tests.py` before switching |
