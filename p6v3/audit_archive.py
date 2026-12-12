"""Retention: move audit rows older than <before> into a compressed, checksummed archive, verify it, then delete them from the live log.
python audit_archive.py <before, e.g. 2026-11-28>      Policy (write yours down): live and searchable 90 days; archived 13 months; then deleted."""
import gzip, hashlib, json, os, sqlite3, sys
before = sys.argv[1]
c = sqlite3.connect("/srv/auto-lab/data/directory.db"); c.row_factory = sqlite3.Row
rows = [dict(r) for r in c.execute("SELECT * FROM log WHERE at < ? ORDER BY at", (before,))]
if not rows: sys.exit("nothing to archive")
os.makedirs("archive", exist_ok=True)
path = f"archive/directory-log-{rows[0]['at'][:10]}_to_{rows[-1]['at'][:10]}.jsonl.gz"
with gzip.open(path, "wt") as f:
    for r in rows: f.write(json.dumps(r) + "\n")
digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
back = [json.loads(l) for l in gzip.open(path, "rt")]                 # verify before deleting anything
assert back == rows, "archive doesn't match the live rows; nothing deleted"
with open("archive/MANIFEST", "a") as m: m.write(f"{digest}  {os.path.basename(path)}  {len(rows)} rows\n")
with c: n = c.execute("DELETE FROM log WHERE at < ?", (before,)).rowcount
print(f"archived {len(rows)} rows to {path} ({os.path.getsize(path)} bytes), sha256 {digest[:16]}...; deleted {n} from the live log")
