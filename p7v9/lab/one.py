"""Time one model call. python one.py"""
import time
from model import ask
t0 = time.time()
try: ask([{"role": "system", "content": "Classify this ticket."}, {"role": "user", "content": "VPN keeps dropping."}]); print(f"answered in {time.time() - t0:.1f}s")
except Exception as e: print(f"{type(e).__name__} after {time.time() - t0:.1f}s")
