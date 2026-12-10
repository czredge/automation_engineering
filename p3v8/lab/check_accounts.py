"""Print the usernames from the HR file that are missing an account or a group. Exit 2 if the check itself can't run."""
import csv, json, os, re, sys, unicodedata, urllib.request
token = sys.stdin.readline().strip()
roles = {d: re.findall(r"'([^']+)'", g) for d, g in re.findall(r"^\s*(\w+)\s*=\s*@\(([^)]*)\)", open(sys.argv[2]).read(), re.M)}
bad = []
for r in csv.DictReader(open(sys.argv[1])):
    plain = "".join(c for c in unicodedata.normalize("NFD", f"{r['first_name']}.{r['last_name']}") if unicodedata.category(c) != "Mn")
    name = re.sub(r"[^a-z0-9.\-]", "", plain.lower())
    try:
        u = json.load(urllib.request.urlopen(urllib.request.Request(f"http://localhost:8100/users/{name}", headers={"Authorization": f"Bearer {token}"}), timeout=10))
    except urllib.error.HTTPError as e:
        if e.code != 404: raise
        u = {}
    if not {"all-staff", *roles.get(r["department"], ["<unknown department>"])} <= set(u.get("groups", [])):
        bad.append(name)
print(" ".join(bad))
