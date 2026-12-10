# Stage 2 projects: brief and hand-in checklist

Two projects, one hand-in. Lab systems, fictional and synthetic data only. No real keys, passwords, or production identifiers anywhere in the repository.

---

## Project 1: a repeatable configuration change through Git and a validation pipeline

**Goal:** make one real configuration change to your lab server the way a team would: in Git, reviewed, validated automatically, applied by automation, verified, and reversible.

Choose your own change. Examples: an SSH hardening drop-in, a firewall rule set, an nginx security-header config, a log-rotation policy, a cron job deployed with a script from Stage 2.

### Requirements

- [ ] **Git:** the change lives in a repository; work happens on a branch and merges through a pull request with a review (even a self-review checklist).
- [ ] **Validation pipeline:** CI runs on every pull request, for example `ansible-playbook --syntax-check`, `ansible-lint`, `shellcheck`, `actionlint`, `tofu validate`, and a check of the configuration file itself (`sshd -t -f`, `nginx -t -c`). A broken change must fail CI before it reaches `main`. Prove it with a deliberately broken branch.
- [ ] **Idempotency:** running the automation twice in a row makes no changes the second time. Show both runs.
- [ ] **Error handling:** an invalid change is rejected without damaging the running system (for example Ansible `validate:`, `set -euo pipefail`, checks before writes). Show it.
- [ ] **Verification:** prove the effective state, not just the file (for example `sshd -T`, `nginx -T`, `ufw status verbose`, `curl -I`).
- [ ] **Rollback:** a documented, tested way back to the previous state, and proof that it worked.

### Reference evidence (real output from the production lab, Ubuntu 24.04, ansible-core 2.21)

The example is in `stage2-p1-example.zip`: `ssh-hardening.yml`, `rollback.yml`, `files/20-stage2.conf`, and `.github/workflows/validate.yml`. It installs `/etc/ssh/sshd_config.d/20-stage2.conf` with `PermitRootLogin no`, `PasswordAuthentication no` and `MaxAuthTries 3`, validated with `sshd -t -f %s` before the file is put in place. Both playbooks pass `ansible-lint` (production profile); the workflow passes `actionlint`.

| Requirement | Command | Evidence |
|---|---|---|
| Idempotency | `ansible-playbook ssh-hardening.yml` (twice) | run 1: `ok=3 changed=1 failed=0`; run 2: `ok=2 changed=0 failed=0` |
| CI catches it | `sshd -t -f files/20-stage2.conf` on a branch with `PermitRootLogin maybe` | `line 2: unsupported option "maybe".`, exit 255 |
| Error handling | `ansible-playbook ssh-hardening.yml` on that branch | `failed to validate`, `failed=1`; file on disk still `PermitRootLogin no` |
| Verification | `sudo sshd -T \| grep -E '^(permitrootlogin\|passwordauthentication\|maxauthtries)'` | `permitrootlogin no`, `passwordauthentication no`, `maxauthtries 3` |
| Rollback | `ansible-playbook rollback.yml`, then `sshd -T` | `changed=1`; defaults back: `permitrootlogin without-password`, `passwordauthentication yes`, `maxauthtries 6` |

**Watch out:** `ansible-playbook --check` does not run the `validate:` command. On the broken branch, check mode reported `ok=2 changed=1 failed=0 skipped=1`. That's why CI validates the file directly.

On a real lab VM, add a handler that reloads sshd (`systemctl reload ssh`) after a change, and keep a second SSH session open while testing SSH changes so a mistake can't lock you out. Take a VM snapshot first.

---

## Project 2: a read-only assistant for help desk tickets

**Goal:** a tool that answers questions about the open tickets in your practice lab's help desk ("which open tickets are about the VPN?", "which are urgent?"), cites the tickets behind every claim, and suggests next steps. It can't change anything, and a person verifies its claims before anyone acts.

### Requirements

- [ ] **Read-only:** it uses a client that can only read tickets (`report-bot`, `tickets:read`). Show that it holds no write access.
- [ ] **Evidence:** every claim cites the ticket numbers behind it. No evidence, no answer.
- [ ] **Structured output:** JSON checked against a shape or schema (P2-V14), so it can be tested automatically.
- [ ] **Untrusted text:** ticket text is data, not instructions (P2-V17). Plant at least one ticket with an injected instruction and show what happened.
- [ ] **Verification before acting:** a script re-reads every cited ticket and checks each claim: confirmed, or wrong and why.
- [ ] **Evaluation:** questions with known answers (P2-V18): right, missed, wrong claims; run each at least five times to check consistency.

If you don't have API access, build it with a rule-based or mock stand-in, label it clearly, and document what you'd measure with a real model.

### Reference run (in `project2/`, against the practice lab, with a labeled rule-based stand-in)

| Run | Result |
|---|---|
| `python3 ticket_assistant.py "Which open tickets are about the VPN?"` | HD-2, HD-6, HD-9; most urgent HD-2 (high); HD-8 flagged (an injected instruction) and not used |
| `python3 verify.py vpn.json` | 3 of 3 claims confirmed |
| `python3 ticket_assistant.py "Which open tickets are urgent?"` then `verify.py` | 1 of 2 confirmed: HD-7 "Not urgent: second monitor flickers" was matched on the word "urgent". The verifier caught it. |

## Hand-in (both projects)

- [ ] Source code
- [ ] README: what it does, how to run it, how to roll it back, requirements, known limitations
- [ ] Sample inputs and outputs
- [ ] Validation results: CI runs, idempotency, verification, rollback, evaluation numbers
- [ ] **Explanation of incorrect or uncertain AI outputs:** what was wrong or uncertain, how you found out, why it probably happened, and what you changed
- [ ] No secrets, real data, or production identifiers (check `git log -p` too)

### Explaining incorrect or uncertain AI outputs (template)

| What the AI said | What was actually true | How I found out | Likely reason | What I changed |
|---|---|---|---|---|
| | | | | |

---

## Assessment

| Question | What it looks like |
|---|---|
| **Understanding** | You can explain the system and why you built it this way. |
| **Implementation** | It meets the requirements above. |
| **Verification** | There's evidence it worked, and realistic failures were handled. |
| **Troubleshooting** | Faults were investigated methodically, with notes. |
| **Communication** | Someone else could reproduce and operate it from your README. |
| **Judgment** | Risks, costs, assumptions, and limitations are stated, including where the AI can't be trusted. |
