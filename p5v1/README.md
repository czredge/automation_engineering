# P5-V1 · Workflow Engines and Low-Code Tools

Stage 5 · Workflow Automation Platforms · Lesson 49 of 88

*Rebuild the help desk to chat integration in n8n, a self-hosted workflow tool: a webhook, a signature check, a decision and two API calls. The first version rejects every real webhook, because JavaScript and Python write the same JSON differently. Then retries, credentials and an execution history you get for free.*

**Video:** this lesson's video is linked from chapter P5-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Run n8n and rebuild the Stage 4 integration as a workflow.

## Before you start

**Builds on:** P4-V5 (signed webhooks), P4-V9 (the integration)

**Before you start:** Lab folder `p5v1` (includes `ticket-to-chat.json` and `build_workflow.py`). Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`build_workflow.py`](build_workflow.py)
- [`check_signature.js`](check_signature.js)
- [`check_signature_v1.js`](check_signature_v1.js)
- [`executions.py`](executions.py)
- [`larkfield.py`](larkfield.py)
- [`n8n_api.py`](n8n_api.py)
- [`new_ticket.py`](new_ticket.py)
- [`register.py`](register.py)
- [`ticket-to-chat.json`](ticket-to-chat.json)

## Steps

1. Run n8n (self-hosted, community edition): 
```
docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n \
  -e GENERIC_TIMEZONE=UTC -e NODE_FUNCTION_ALLOW_BUILTIN=crypto -e N8N_BLOCK_ENV_ACCESS_IN_NODE=false \
  -e HELPDESK_WEBHOOK_SECRET="$(cat webhook-secret)" docker.n8n.io/n8nio/n8n
```
 Without Docker: `npm install n8n && npx n8n start`, with the same environment variables.
2. Open `localhost:5678`, create the owner account, then **Settings › n8n API** › create an API key. Save it in `~/.lab/n8n-api-key` (mode 600).
3. Add the two credentials: OAuth2 client credentials for the help desk, and a header credential for the chat bot token. Then build the five nodes (webhook, signature check, IF, post to chat, link back) in the editor, or import `ticket-to-chat.json`, or build the first try through the API: 
```
python build_workflow.py check_signature_v1.js
python register.py http://localhost:5678/webhook/ticket-created
python new_ticket.py 'Cold room door alarm' urgent && sleep 4 && python executions.py 1
```
4. Note why real webhooks fail the first signature check. Then fix it with the raw body (`python build_workflow.py`), and send a forgery with `curl`: note the forger's status code, and where you see the rejection.
5. Make chat fail twice, and open the execution: how long it took, and which setting retried. Then create a ticket while n8n is stopped, and note what happens to it.
6. List what the Python version did that the workflow doesn't, and what's now stored where (the workflow, the credentials, the webhook secret), and who can see each one.

## You're done when

- [ ] A real urgent ticket goes to chat through the workflow, with a link back.
- [ ] A forged request is rejected, and you can show where.
- [ ] You've listed what the workflow doesn't do that the Stage 4 code did, such as catching up on missed events.

## If it doesn't work

- **Every real delivery fails the signature check.** The Code node signs `JSON.stringify(body)`, which differs byte for byte from what Python's `json.dumps` produced. Check the raw body, as `check_signature.js` does.
- **The Code node can't use `crypto`, or can't read the secret.** Start n8n with `NODE_FUNCTION_ALLOW_BUILTIN=crypto` and `N8N_BLOCK_ENV_ACCESS_IN_NODE=false`. The second lets every Code node read every environment variable: weigh that before production.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v9](../p4v9/) · [All lessons](../README.md) · [p5v2 →](../p5v2/)
