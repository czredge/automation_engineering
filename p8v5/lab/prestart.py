"""Nightly: for each signed contract in the HR export, open one pre-start ticket and ask the manager, once.
Pilot departments only; bad rows are rejected and reported; safe to run again; every action logged.
python prestart.py <hr_export.csv> [--dry-run]"""
import csv, datetime, json, os, sqlite3, sys
from larkfield import HelpDesk, Chat
PILOT = set(os.environ.get("PILOT_DEPARTMENTS", "Warehouse").split(","))
REQUIRED = ("employee_ref", "first_name", "last_name", "role", "department", "manager", "contract_signed", "start_date")
db = sqlite3.connect(os.environ.get("PRESTART_DB", "prestart.db"), isolation_level=None)
db.execute("CREATE TABLE IF NOT EXISTS done (ref TEXT PRIMARY KEY, ticket INTEGER, asked INTEGER DEFAULT 0, at TEXT)")
dry = "--dry-run" in sys.argv
MESSAGE = ("@{manager}: {name} starts on {start} as {role}. So their equipment is ready on day one, please answer on their ticket "
           "within 2 working days: https://helpdesk.larkfield.example/HD-{ticket}\n"
           "Send: 1) laptop or scanner (or both), 2) shared drives and mailboxes, 3) anything else. Most warehouse roles: \"scanner, Warehouse-Ops drive\".\n"
           "Takes two minutes. Questions or feedback: #it-ops. Guide: https://helpdesk.larkfield.example/kb/new-starter-requests")
def log(**e):
    with open("prestart.log", "a") as f: f.write(json.dumps({"at": datetime.datetime.now().isoformat(timespec="seconds"), **e}) + "\n")
def problem(r):
    missing = [k for k in REQUIRED if not (r.get(k) or "").strip()]
    if missing: return "missing " + ", ".join(missing)
    try: signed, start = datetime.date.fromisoformat(r["contract_signed"]), datetime.date.fromisoformat(r["start_date"])
    except ValueError as e: return f"bad date ({e})"
    if start < signed: return "start date is before the contract was signed"
def main(path):
    hd, chat = (None, None) if dry else (HelpDesk("helpdesk-staff", "tickets:create"), Chat())
    counts = {"created": 0, "already done": 0, "not in pilot": 0, "rejected": 0}
    for r in csv.DictReader(open(path)):
        ref = r.get("employee_ref", "?")
        if r.get("department") not in PILOT: counts["not in pilot"] += 1; continue
        why = problem(r)
        if why:
            counts["rejected"] += 1; log(ref=ref, action="rejected", reason=why); print(f"REJECTED {ref}: {why}" + (" (dry run: HR not told)" if dry else " (HR has been told)"))
            if not dry: chat.post("it-ops", {"author": "it-prestart", "text": f"HR export row {ref} rejected: {why}. @sam.reyes please fix it in the HR system."}, idempotency_key=f"prestart-reject-{ref}-{why}")
            continue
        row = db.execute("SELECT ticket, asked FROM done WHERE ref=?", (ref,)).fetchone()
        if row and row[1]: counts["already done"] += 1; continue
        if dry: print(f"would create  {ref} {r['first_name']} {r['last_name']}  starts {r['start_date']}"); continue
        ticket = row[0] if row else hd.request("POST", "/tickets", json={"requester": r["manager"], "priority": "normal",
            "title": f"Pre-start {ref}: {r['first_name']} {r['last_name']}, {r['role']}, starts {r['start_date']}",
            "description": f"Contract signed {r['contract_signed']}. Manager: {r['manager']}. Equipment and access: waiting for the manager."})["id"]
        db.execute("INSERT OR REPLACE INTO done (ref, ticket, asked, at) VALUES (?,?,0,?)", (ref, ticket, datetime.date.today().isoformat()))
        log(ref=ref, action="ticket", ticket=ticket)
        chat.post("managers", {"author": "it-prestart", "text": MESSAGE.format(manager=r["manager"], name=f"{r['first_name']} {r['last_name']}",
                  start=r["start_date"], role=r["role"], ticket=ticket)}, idempotency_key=f"prestart-{ref}")
        db.execute("UPDATE done SET asked=1 WHERE ref=?", (ref,)); log(ref=ref, action="asked manager", manager=r["manager"], ticket=ticket)
        counts["created"] += 1; print(f"HD-{ticket}  {ref} {r['first_name']} {r['last_name']}  starts {r['start_date']}")
    log(action="run", **{k.replace(" ", "_"): v for k, v in counts.items()}); print(", ".join(f"{v} {k}" for k, v in counts.items()))
    return counts
if __name__ == "__main__": main(sys.argv[1])
