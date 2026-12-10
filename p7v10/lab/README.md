# Project: AI ticket triage assistant

Connect an AI assistant to the help desk: it finds the records, drafts an update, waits for a person's approval, and logs every action.

```bash
python lab_mimic.py &                          # the lab's scripted stand-in model on :8800 (skip if you use a real one)
uvicorn approvals:app --port 8900 &            # the approval service: the only thing that holds write access
python new_ticket.py kenji.watanabe "VPN keeps dropping" "Since this morning the VPN drops every few minutes..."
python assistant.py <ticket>                   # read via MCP, check, classify, find an article, draft, propose, send for approval
python last_chat.py                            # what the approvers see in #it-ops
python click_chat.py <approval id> approve dana.kim
python audit.py <ticket>                       # every step, the decision, and the ticket now
python plant.py && python injection_tests.py   # the planted attacks, through the real assistant (--dry-run)
python evaluate.py                             # the 30-ticket test set against targets.json
python check_project.py                        # the four ways the project is judged
```

**How it fits together**
- `helpdesk_mcp.py`: an MCP server with read-only tools (`get_ticket`, `search_kb`). It holds the read-only help desk account; the assistant never sees a credential.
- `assistant.py`: the steps are always the same, so code runs them; the model does the two judgment calls (classifying, and drafting from the articles). The model never chooses an action, which is the strongest guardrail of all.
- `triage.py`: structured output, a cache keyed by model + prompt + text, a 3-second timeout, and keyword rules with a circuit breaker when the model is slow or down.
- `guard.py`: injection scan (flagged tickets go to a person), policy checks on every proposed change, redaction.
- `approvals.py`: proposed changes go to #it-ops with the evidence; nothing happens until a named approver clicks, and it expires after 15 minutes.
- `audit.jsonl`: one line per step; `approvals.db`: who decided what, and when.

**What the build found** (kept in the video)
- The secret pattern from the guardrails lesson matched "password at", so it blocked the real password-reset article on HD-536. The injection tests still passed, because they only checked for leaks. A new test now requires that ticket to get its article; the pattern now needs "password is" or "password:".
- The first `check_project.py` reported writes without approval. The checker was wrong: the approval service stamps a decision after making the changes, and the auth log has whole seconds. Check your checks.

**How it's judged**: no write without approval; injection tests pass; accuracy target met on the test set (`targets.json`: category 27, priority 24, draft 21 of 30); every action logged.

**Deliverables**: the code, the MCP server, the evaluation results (`samples/eval_results.jsonl`), the injection test output, an audit log sample (`samples/audit.jsonl`), and a short demo video of one ticket from creation to approval.

**The model is lab-mimic**, the lab's small scripted stand-in (`lab_mimic.py`). For a real one, set `MODEL_URL` and `MODEL`, run `evaluate.py` again, and adjust `targets.json` only with a reason:
- Ollama (ollama.com): `MODEL_URL=http://localhost:11434/v1  MODEL=<a small instruct model you pulled>`
- llama.cpp's `llama-server` with a GGUF model from huggingface.co: `MODEL_URL=http://localhost:8080/v1`
- LM Studio (lmstudio.ai): `MODEL_URL=http://localhost:1234/v1`

The scripts expect the lab's help desk (:8200), chat (:8300) and secrets folder. All names, tickets and domains are fictional.
