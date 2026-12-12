#!/bin/sh
# Install the ticket digest job: its own system account, read-only help desk credentials, and an hourly timer.
set -e
id digest >/dev/null 2>&1 || useradd --system --no-create-home --shell /usr/sbin/nologin digest
install -d -m 755 /opt/ticket-digest && install -m 644 ticket_digest.py /opt/ticket-digest/
install -d -m 750 -o root -g digest /etc/ticket-digest
LAB=${LAB:-$HOME/practice-lab}
SECRET=$(python3 -c "import json,sys; print(json.loads(dict(l.rstrip().split('=',1) for l in open('$LAB/.env'))['TICKETING_CLIENTS'])['report-bot']['secret'])")
CHAT=$(sed -n 's/^CHAT_BOT_TOKEN=//p' $LAB/.env)
umask 027
printf 'HELPDESK_URL=http://127.0.0.1:8200\nHELPDESK_CLIENT=report-bot\nHELPDESK_SECRET=%s\nCHAT_URL=http://127.0.0.1:8300\nCHAT_BOT_TOKEN=%s\n' "$SECRET" "$CHAT" > /etc/ticket-digest/digest.env
chown root:digest /etc/ticket-digest/digest.env && chmod 640 /etc/ticket-digest/digest.env
install -m 644 ticket-digest.service ticket-digest.timer /etc/systemd/system/
systemctl daemon-reload && systemctl enable --now ticket-digest.timer
echo "installed: $(systemctl is-active ticket-digest.timer) timer, credentials $(stat -c '%A %U:%G' /etc/ticket-digest/digest.env)"
