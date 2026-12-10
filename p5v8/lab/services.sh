#!/bin/bash
# services.sh start|stop : the provisioner and the auditor, in the background (logs: provisioner.log, auditor.log)
cd "$(dirname "$0")"
if [ "$1" = stop ]; then [ -f services.pids ] && kill $(cat services.pids) 2>/dev/null; rm -f services.pids; exit 0; fi
: > services.pids
for s in provisioner auditor; do setsid nohup python -u $s.py >> $s.log 2>&1 & echo $! >> services.pids; done
sleep 2; echo "running: provisioner auditor"
