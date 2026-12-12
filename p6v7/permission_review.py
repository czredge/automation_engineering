"""Permission review for the access-request process: every identity it uses, and what each may do.
Reads the broker, the directory's accounts and the running containers' settings: what IS allowed, not what we meant."""
import json, subprocess
sh = lambda c: subprocess.run(c, shell=True, capture_output=True, text=True).stdout
perms = {l.split("\t")[0]: l.split("\t")[1:] for l in sh("rmq list_permissions -p /").splitlines()[1:] if l.strip()}
tags = {l.split("\t")[0]: l.split("\t")[1] for l in sh("rmq list_users").splitlines()[1:] if l.strip()}
dirs = json.load(open("/srv/auto-lab/data/directory-accounts.json"))
def login(container):
    env = json.loads(sh(f"docker inspect {container} --format '{{{{json .Config.Env}}}}'") or "[]")
    return next((e.split("=", 1)[1] for e in env if e.startswith("AMQP_USER=")), "guest")
rows = [("n8n workflow", "broker", "n8n"), ("n8n workflow", "directory", "svc-n8n"),
        ("provisioner", "broker", login("access-provisioner-1")), ("provisioner", "directory", "svc-provisioner"),
        ("auditor", "broker", login("access-auditor-1")), ("monitor", "broker", "monitor")]
print(f"{'part':<14} {'system':<10} {'identity':<18} may")
for part, system, ident in rows:
    if system == "broker":
        p = perms.get(ident, ["-", "-", "-"]); may = f"configure {p[0]!r}  write {p[1]!r}  read {p[2]!r}  tags {tags.get(ident, '')}"
        if p[0] == ".*" or p[1] == ".*" or p[2] == ".*": may += "   <-- everything"
    else: may = " ".join(dirs[ident]["perms"])
    print(f"{part:<14} {system:<10} {ident:<18} {may}")
