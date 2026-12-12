"""The same citation check, applied to an answer given without retrieval."""
import re, subprocess, sys
a = subprocess.run([sys.executable, "ask_direct.py", sys.argv[1]], capture_output=True, text=True).stdout.strip()
print(a); print("citation check:", "ok" if re.search(r"\[KB-\d+\]", a) else "FAILED (no source cited)")
