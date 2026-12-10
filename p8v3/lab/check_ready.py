"""Is it ready for the pilot? Runs the automated part of the hardening checklist against a script.
python check_ready.py <script.py>      (uses test_export.csv: one good row, one bad row, one outside the pilot)"""
import os, re, subprocess, sys, tempfile
from larkfield import HelpDesk
script = sys.argv[1]; hd = HelpDesk("report-bot", "tickets:read")
def tickets():
    out, cursor = [], 0
    while True:
        page = hd.request("GET", "/tickets", params={"limit": 100, "cursor": cursor}); out += page["items"]
        if not page.get("next_cursor"): return out
        cursor = page["next_cursor"]
before = max(t["id"] for t in tickets())
env = {**os.environ, "PILOT_DEPARTMENTS": "Readiness-Test", "PRESTART_DB": tempfile.mktemp(suffix=".db")}
run = lambda: subprocess.run([sys.executable, script, "test_export.csv"], capture_output=True, text=True, env=env)
first, second = run(), run()
new = [t for t in tickets() if t["id"] > before and "Test" in t["title"]]
results = []
def check(name, ok, detail): results.append(ok); print(f"{'PASS' if ok else 'FAIL'}  {name:<34} {detail}")
check("runs without crashing", first.returncode == 0 and second.returncode == 0, f"exit codes {first.returncode}, {second.returncode}")
check("safe to run twice (no duplicates)", sum("Starter" in t["title"] for t in new) == 1, f"{sum('Starter' in t['title'] for t in new)} ticket(s) for T-9001 after two runs")
check("bad rows rejected, not ticketed", not any("Nodate" in t["title"] for t in new), f"{sum('Nodate' in t['title'] for t in new)} ticket(s) for the row with no start date")
check("pilot departments only", not any("Otherdept" in t["title"] for t in new), f"{sum('Otherdept' in t['title'] for t in new)} ticket(s) outside the pilot")
code = open(script).read()
check("no secrets in the code", not re.search(r"(?i)(secret|token|password)\s*=\s*['\"][^'\"]{8,}", code), "credentials come from the secrets folder")
check("every action logged", "log(" in code and os.path.exists("prestart.log"), "prestart.log" if os.path.exists("prestart.log") else "no run log")
print(f"{sum(results)} of {len(results)} automated checks passed: {'GO for the pilot, if the manual items are done too' if all(results) else 'NO-GO'}")
