#!/bin/bash
# smoke.sh <requester> <group> <leaver>: run every automation once, the way it normally runs, and say which ones still work
cd /srv/auto-lab/work
ok() { [ $1 -eq 0 ] && echo "ok    $2" || echo "FAIL  $2"; }
docker exec auto-vm systemctl start onboarding.service >/dev/null 2>&1; ok $? "onboarding (daily timer)"
curl -sf localhost:5678/webhook/new-starters -o /tmp/starters.json && ! grep -q '"status":403' /tmp/starters.json; ok $? "n8n: new starters"
n=$(cd access && python audit.py | wc -l); (cd access && /usr/local/bin/python3 submit_access.py "$1" "$2" "smoke test" >/dev/null && sleep 3 && /usr/local/bin/python3 click.py "$(python mail.py 1 | grep Approve: | cut -d' ' -f2)" >/dev/null && sleep 4)
(cd access && python audit.py | tail -n +$((n+1)) | grep -q provisioned); ok $? "n8n + provisioner: access request: $1 -> $2"
(cd events && python publish_left.py "$3" >/dev/null && sleep 4 && tail -n 3 jobs.log | grep -q "removed"); ok $? "offboarding: $3 left"
(cd groupcheck && python check_groups.py >/dev/null); ok $? "group check"
