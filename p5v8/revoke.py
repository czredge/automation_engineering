"""Take access away again, and put it in the audit trail: python revoke.py <request id> <username> <group> <who> <why>"""
import sys, requests
from access_mq import connect, audit
rid, user, group, who, why = sys.argv[1:6]
r = requests.delete(f"http://localhost:8100/users/{user}/groups/{group}", headers={"Authorization": "Bearer " + open("/srv/auto-lab/secrets/directory-token").read().strip()}, timeout=10)
print("directory:", r.status_code)
r.raise_for_status()
conn, ch = connect(); audit(ch, rid, "revoked", who, f"{user} removed from {group}: {why}"); conn.close()
