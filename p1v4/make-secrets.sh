#!/bin/sh
# Make the lab's fictional credentials, once. They live in .env (mode 600), never in compose.yaml or git.
set -e
[ -f .env ] && { echo ".env already exists: keeping it"; exit 0; }
umask 077
rnd() { python3 -c "import secrets; print(secrets.token_hex(12))"; }
cat > .env <<EOT
TICKETING_CLIENTS={"integration": {"secret": "lab-int-$(rnd)", "scopes": ["tickets:read", "tickets:write"]}, "report-bot": {"secret": "lab-rep-$(rnd)", "scopes": ["tickets:read"]}}
CHAT_BOT_TOKEN=lab-chat-$(rnd)
EOT
echo "wrote .env (mode $(stat -c %a .env))"
