# Lab: a read-only lab health assistant

An agent loop with tool use: the model asks for tools, and this code checks each request against a policy, runs the allowed ones itself (fixed commands, no shell) and sends the output back, for at most eight steps. Every tool call goes to `audit.jsonl`.

```bash
pip install anthropic
python3 test_policy.py                                  # test the guardrails first, without the model
python3 lab_health_agent.py --mock                      # scripted stand-in planner: no key, no cost
cat audit.jsonl
python3 lab_health_agent.py --mock --allow-changes      # restart is offered, but a person must type the service name
export ANTHROPIC_API_KEY=...                            # only with approval; never commit it
python3 lab_health_agent.py "nginx seems down on lab-web-01, what's going on?"
```

| File | What it is |
|---|---|
| `lab_health_agent.py` | the assistant: tools `check_service`, `read_log`, `list_ports`, and `restart_service` only with `--allow-changes` and human approval; allowlists, a 5-second timeout, an output cap and an eight-step limit, all in code |
| `test_policy.py` | guardrail tests: a path instead of a log name, a command hidden in a service name, a restart in read-only mode, a tool that doesn't exist, and the calls that must still work (runs with `pytest` too) |

`--mock` replaces the model with a scripted planner (a fixed sequence of four tool calls and a templated summary) behind a fake HTTP connection, so the real SDK, loop, policy and audit code all run, and the tools run for real on your lab VM. To see the lesson's diagnosis, break nginx first: start something else on port 80, such as `sudo python3 -m http.server 80`, then restart nginx so it fails. With a real model, the sequence of tool calls will vary.

Run it as an unprivileged user, such as a new `labhealth` account. `ss -ltn` needs no root; reading logs needs the right group (on Ubuntu, `adm` for `/var/log/syslog` and the nginx logs). Tool output goes to the API, so use it on lab systems only.

To extend it, add one read-only tool (for example a certificate's expiry date), add it to the policy, and add tests for it to `test_policy.py` before you run it.
