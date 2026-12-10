"""Inventory: which credentials do our automations use, and who shares them?
Scans the code of the automations that run in production, plus n8n's stored credentials and the broker's users."""
import re, subprocess, sys, collections
from pathlib import Path
sys.path.insert(0, "../n8n"); from n8n_api import call
AUTOMATIONS = {"onboarding": "../onboarding", "n8n workflows": "../n8n", "access provisioner": "../access", "offboarding jobs": "../events", "group check": "../groupcheck"}
PATTERNS = [(r"/srv/auto-lab/secrets/([\w.-]+)", "file {}"), (r"\$env\.(\w+)", "n8n env {}"), (r"DIRECTORY_TOKEN_FILE", "file directory-token"),
            (r"pika\.ConnectionParameters\(\"localhost\"\)", "rabbitmq guest (default login)")]
used = collections.defaultdict(set)
for name, d in AUTOMATIONS.items():
    for f in Path(d).glob("*"):
        if f.suffix not in (".py", ".js", ".ps1", ".sh", ".toml") or f.name.startswith(("build_", "shot", "test_")): continue
        text = f.read_text(errors="ignore")
        for pat, label in PATTERNS:
            for m in re.finditer(pat, text): used[label.format(*m.groups())].add(f"{name}: {f.name}")
# n8n reads some secrets from its environment: map each variable back to the file it came from
start = open("/usr/local/bin/n8n-start").read()
for var, src in re.findall(r"(\w+)=\$\(cat ([^)]+)\)", start):
    label = f"n8n env {var}"
    if label in used: used["file " + Path(src).name] |= {u + f" (as ${var})" for u in used.pop(label)}
for w in call("GET", "/workflows")["data"]:      # (this API key can't list credentials, but it can see which ones each workflow uses)
    for n in w["nodes"]:
        for c in (n.get("credentials") or {}).values(): used[f"n8n credential '{c['name']}'"].add(f"n8n workflows: {w['name']}")
print(f"{'credential':<40} used by")
for cred, users in sorted(used.items(), key=lambda x: -len(x[1])):
    owners = sorted({u.split(':')[0] for u in users})
    print(f"{cred:<40} {len(users):>2} places in {len(owners)} automation(s): {', '.join(owners)}")
r = subprocess.run(["rmq", "list_permissions"], capture_output=True, text=True); print("\nbroker permissions:\n" + (r.stdout or r.stderr).strip())
