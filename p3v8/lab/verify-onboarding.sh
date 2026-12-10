#!/bin/bash
# Checks the onboarding project: accounts and groups, one welcome each, safe rerun, schedule and trigger, no token leaks.
# Runs on the lab machine; 'vm' runs a command on the lab VM.
vm() { docker exec auto-vm bash -c "$1"; }
TOKEN=$(cat /srv/auto-lab/secrets/directory-token)
api() { curl -s -H "Authorization: Bearer $TOKEN" "localhost:8100$1"; }
mails() { curl -s "localhost:8025/api/v1/search?query=subject:Welcome" | python3 -c 'import sys,json; print(json.load(sys.stdin)["messages_count"])'; }
pass=0; fail=0; ok() { echo "PASS  $1"; pass=$((pass+1)); }; bad() { echo "FAIL  $1"; fail=$((fail+1)); }

# 1. every hire in the HR file has an account with the groups for their department
docker exec auto-vm cat /srv/hr/new-hires.csv > /tmp/hr-check.csv
missing=$(env -u http_proxy python3 onboarding/check_accounts.py /tmp/hr-check.csv onboarding/roles.psd1 <<< "$TOKEN"); rc=$?
[ $rc != 0 ] && { bad "the account check itself failed (exit $rc)"; missing="<check failed>"; }
[ $rc = 0 ] && [ -z "$missing" ] && ok "every new hire has an account and all their groups" || bad "missing accounts or groups: $missing"

# 2. one welcome per hire in the ledger
dups=$(vm "sort /var/lib/onboarding/welcome-sent.txt | uniq -d | wc -l"); n=$(vm "wc -l < /var/lib/onboarding/welcome-sent.txt"); hires=$(vm "tail -n +2 /srv/hr/new-hires.csv | wc -l")
[ "$dups" = 0 ] && [ "$n" = "$hires" ] && ok "welcome ledger: $n hires, no duplicates" || bad "welcome ledger: $n entries for $hires hires, $dups duplicates"

# 3. a rerun changes nothing and sends nothing
before=$(mails); vm "systemctl start onboarding.service" >/dev/null 2>&1; rc=$?; after=$(mails)
[ $rc = 0 ] && ok "rerun succeeds (report: everyone onboarded)" || bad "rerun failed (exit $rc): see journalctl -u onboarding.service"
[ "$before" = "$after" ] && ok "rerun sent no emails ($after before and after)" || bad "rerun sent $((after-before)) emails"
changed=$(vm "journalctl -u onboarding.service -o cat --since '-20s' | grep -cE ' (created|fixed) '")
[ "$changed" = 0 ] && ok "rerun changed no accounts" || bad "rerun changed $changed accounts"

# 4. schedule and trigger
[ "$(vm 'systemctl is-enabled onboarding.timer onboarding-hr.path' | sort -u)" = enabled ] && ok "timer and HR-file trigger enabled" || bad "timer or trigger not enabled"

# 5. no token in unit files, journal, files or process environments on the VM
# the token goes in on stdin, not in the environment: otherwise the check finds it in its own processes
leaks=$(docker exec -i auto-vm bash -c 'read -r T; echo $(( $(journalctl --no-pager | grep -c -- "$T") + $(grep -rls -- "$T" /etc /opt /var/log /var/lib/onboarding /srv/hr /home 2>/dev/null | wc -l) + $(grep -ls -- "$T" /proc/[0-9]*/environ 2>/dev/null | wc -l) ))' <<< "$TOKEN")
[ "$leaks" = 0 ] && ok "token found nowhere (journal, files, process environments)" || bad "token found in $leaks places"

echo "$pass passed, $fail failed"; [ $fail = 0 ]
