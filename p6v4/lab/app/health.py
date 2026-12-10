"""Health check: healthy only if the worker touched its heartbeat file in the last 30 seconds (it does so only while its broker connection works)."""
import os, sys, time
f = os.environ.get("HEARTBEAT_FILE", "/tmp/worker.alive")
age = time.time() - os.path.getmtime(f) if os.path.exists(f) else None
print(f"heartbeat {'missing' if age is None else f'{age:.0f}s old'}")
sys.exit(0 if age is not None and age < 30 else 1)
