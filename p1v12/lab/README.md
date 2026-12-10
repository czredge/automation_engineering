# Project: build, break and restore an automation job

Your first portfolio project. In the practice lab from the last module, build a small scheduled automation, break it on purpose, restore it with evidence, and explain every step of one run.

**The job:** `ticket_digest.py` runs every hour (a systemd timer), reads the open tickets from the lab help desk with a read-only account, and posts a one-line summary to the team chat.

```bash
# inside the lab VM, with the practice lab's services running (docker compose up -d)
sudo LAB=~/practice-lab ./install.sh                     # a 'digest' system account, credentials in /etc/ticket-digest (640 root:digest), an hourly timer
sudo systemctl start ticket-digest.service && journalctl -u ticket-digest.service -n 3 -o cat
sudo tar -czf /root/digest-baseline.tgz /etc/ticket-digest /opt/ticket-digest /etc/systemd/system/ticket-digest.*
sudo sha256sum /opt/ticket-digest/ticket_digest.py /etc/ticket-digest/digest.env | sudo tee /root/digest-baseline.sha256
# then take a snapshot called project-baseline
```

**Break it (one controlled failure, planned and written down first).** In the video: `chmod 600` on the credentials file, so the `digest` account can't read it: `PermissionError`. Other ideas: a wrong URL in `digest.env`, the help desk container stopped, a typo in the timer, a deleted script.

**Troubleshoot it like you don't know the cause**, one layer at a time: is the timer active? what was the last result? what does the journal say? are the services reachable? can the job's account read what it needs? Record each check and its result.

**Restore and verify:** fix the cause, restore from the tar backup, or roll back the snapshot; say which and why. Evidence: the service result is `success`, the message is in chat, `sha256sum -c` passes. Time the outage, and say how long it would have gone unnoticed.

**Explain one run:** timer → service (as `digest`) → reads its credentials → 127.0.0.1:8200 → help desk token, tickets → 127.0.0.1:8300 → chat message, and where each step leaves evidence (list-timers, the journal, file permissions, the services' logs, the chat).

**Hand in:** an architecture diagram, build notes, recovery evidence (commands, output, timings), and a troubleshooting explanation (symptom, checks, cause, fix, verification). Fictional data only; no secrets in your hand-in.
