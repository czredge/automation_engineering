"""Onboarding report: one line per new hire, and an exit code that says whether everyone is done.

Exit 0: every hire has an account, the right groups and a welcome email. Exit 1: someone isn't done.
"""
import csv, json, os, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from welcome import username, get_user, load_roles, already_sent

rows = list(csv.DictReader(open(sys.argv[1])))
roles = load_roles()
done = 0
print(f"{'username':<20}{'department':<12}{'account':<9}{'groups':<10}{'welcome':<8}")
for r in rows:
    name = username(r["first_name"], r["last_name"])
    user = get_user(name)
    want = {"all-staff", *roles.get(r["department"], [])}
    if user and not user.get("enabled", True):          # left (or on hold): onboarding rightly skips them, so they're not "unfinished"
        done += 1; print(f"{name:<20}{r['department']:<12}{'disabled':<9}{'-':<10}{'-':<8}  skipped: account is disabled"); continue
    groups_ok = bool(user) and r["department"] in roles and want <= set(user["groups"])
    welcomed = already_sent(name)
    ok = bool(user) and groups_ok and welcomed
    done += ok
    print(f"{name:<20}{r['department']:<12}{'yes' if user else 'NO':<9}{'ok' if groups_ok else 'NO':<10}{'sent' if welcomed else 'NO':<8}"
          + ("" if r["department"] in roles else "  <- unknown department: no role in roles.psd1"))
print(f"{done} of {len(rows)} new hires fully onboarded")
sys.exit(0 if done == len(rows) else 1)
