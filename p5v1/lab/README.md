# Lab: workflow engines and low-code tools

Runs n8n (self-hosted, community edition) and rebuilds the stage 4 integration, help desk ticket to chat with a link back, as a workflow.

```bash
# n8n in Docker (the usual way)
docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n \
  -e GENERIC_TIMEZONE=UTC -e NODE_FUNCTION_ALLOW_BUILTIN=crypto -e N8N_BLOCK_ENV_ACCESS_IN_NODE=false \
  -e HELPDESK_WEBHOOK_SECRET="$(cat webhook-secret)" docker.n8n.io/n8nio/n8n
# or without Docker: npm install n8n && npx n8n start  (same environment variables)

# open http://localhost:5678, create the owner account, then Settings > n8n API > create an API key
# save it in ~/.lab/n8n-api-key (mode 600) and adjust n8n_api.py, or build the workflow by hand in the editor
python build_workflow.py check_signature_v1.js      # the first try
python register.py http://localhost:5678/webhook/ticket-created
python new_ticket.py 'Cold room door alarm' urgent && sleep 4 && python executions.py 1
python build_workflow.py                             # the fix
```

| File | What it is |
|---|---|
| `ticket-to-chat.json` | the workflow, exported (import it in the editor: ... > Import from file); credentials are referenced, not included |
| `check_signature_v1.js`, `check_signature.js` | the Code node: first try, and the fix (raw body, constant-time compare) |
| `build_workflow.py`, `n8n_api.py`, `executions.py` | create the workflow and read executions through n8n's API |
| `register.py`, `new_ticket.py`, `larkfield.py` | helpers from the webhooks lesson |
| `WORKSHEET.md` | the task |

Two credentials are created in n8n: an OAuth2 (client credentials) credential for the help desk, and a header credential for the chat bot token. All data is fictional.
