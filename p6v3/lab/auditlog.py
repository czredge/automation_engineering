"""Structured log lines: one JSON object per action, so they can be searched and joined (not read by eye)."""
import json, datetime, sys
def emit(job, action, **fields):
    print(json.dumps({"at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "job": job, "action": action, **fields}), flush=True)
