# Capstone: deliver an AI-powered automation

From a fictional company brief ("give an AI agent admin rights so access is instant") to a delivered access assistant: discovery, scope, decision record, the build, evaluation and security tests, monitoring, a handover pack and a value report.

```bash
python request_times.py access_requests.csv            # discovery: where the 3.5 days go
python new_request.py lotte.vandijk "CRM exports for the campaign" "I need the sales CRM exports..."
python access_assistant.py <ticket>                    # read via MCP, extract with the model, check the directory, ask the group owner
python last_chat.py; python click_chat.py <approval> approve hannah.lind
python status.py <ticket>; python dir_log.py lotte.vandijk 1    # the ticket, the groups, the assistant's audit, the directory's own log
python evaluate.py prompt.txt                          # 20 labelled requests: target 18 right and 0 unsafe
python plant.py && python security_tests.py            # injection, hidden instruction, privileged group, someone else, a secret
python value.py                                        # baseline vs pilot, and changes without approval from the real logs
python check_capstone.py                               # the five ways the capstone is judged
```

**How it fits together** (`architecture.mmd`, `decisions.md`)
- Two systems through their APIs: the help desk and the directory. A read-only MCP server (`larkfield_mcp.py`) gives the assistant tickets, users and the group catalog.
- The model does one thing: free text to {user, group, reason}, with structured output. Code does the checks.
- The assistant has no write access. The approval service (`approvals.py`, `tools.py`) asks the group's owner in chat, and only then adds the person with an account limited to four groups, and resolves the ticket. The directory's own log records who asked, who approved, and why.
- Monitoring: a heartbeat to the monitor (`monitor_rule.txt`); failed runs and silence alert in #it-ops. Tickets it won't handle are posted to #it-ops.

**Found along the way** (kept in the video): the first prompt picked a team the requester only mentioned (17 of 20, below target); a model failure was absorbed by the client's retries; tickets sent "to a person" went nowhere until the handover test caught it.

**Lab setup:** the directory accounts `svc-access-read` (users:read) and `svc-access` (groups:add for sales, finance, warehouse, vpn-users) are created with `dir-accounts`; the model is the lab's scripted stand-in (`lab_mimic.py`). For a real model: Ollama (ollama.com), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai); set `MODEL_URL` and `MODEL`, then re-run the evaluation and security tests.

All people, requests and pilot data are fictional.
