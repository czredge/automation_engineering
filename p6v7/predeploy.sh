#!/bin/bash
# predeploy.sh: before "docker compose up", check each worker can log in to the broker and reach its queue, with the new image and settings
set -e
for svc in provisioner:access.provision auditor:access.audit; do
  docker compose run --rm --no-deps -T ${svc%%:*} python check_login.py ${svc##*:}
done
