#!/bin/sh
# The lab directory: fictional Larkfield users and groups, used from Stage 3 on (port 8100, this VM only).
# Kit addition: the course's directory service (services/directory.py, the version shown in P6-V3), with a start script.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
sudo install -d -o "$(id -un)" /srv/auto-lab/data
mkdir -p ~/.lab && chmod 700 ~/.lab
if [ ! -f ~/.lab/directory-token ]; then
  ( umask 077; python3 -c "import secrets; print('lab-dir-' + secrets.token_hex(12))" > ~/.lab/directory-token )
fi
[ -x ~/.lab/dir-venv/bin/uvicorn ] || { python3 -m venv ~/.lab/dir-venv && ~/.lab/dir-venv/bin/pip install -q fastapi uvicorn; }
cd "$HERE/services"
DIRECTORY_TOKEN="$(cat ~/.lab/directory-token)" nohup ~/.lab/dir-venv/bin/uvicorn directory:app \
  --host 127.0.0.1 --port 8100 >> /srv/auto-lab/data/directory.log 2>&1 &
echo "lab directory on http://localhost:8100 (docs: /docs); token in ~/.lab/directory-token; log in /srv/auto-lab/data/directory.log"
