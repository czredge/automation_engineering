# Handover test: Kim Ito (IT desk-side), using only this pack

| scenario | what happened | change |
|---|---|---|
| Model server down (HD-570) | monitor alert in #it-ops; the ticket was logged "to a person", but **nobody was told** | the assistant now posts "needs a person" in #it-ops |
| Directory down during an approved change (HD-569) | chat said FAILED, nothing half-done; re-ran the ticket, approved again, done | none |
| A request for the it group | went to a person, as the runbook says | none |
| "Which tickets failed while the model was down?" | the alert doesn't name tickets | runbook: `grep to_a_person audit.jsonl` |

Accepted by: Kim Ito (IT desk-side), Dana Kim (security).
