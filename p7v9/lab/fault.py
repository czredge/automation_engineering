"""Make the lab's stand-in model slow or down. python fault.py slow 5000 | down | ok"""
import sys, httpx
f = {"slow": {"delay_ms": int(sys.argv[-1]) if sys.argv[-1].isdigit() else 5000, "fail_next": 0}, "down": {"delay_ms": 0, "fail_next": 1000}, "ok": {"delay_ms": 0, "fail_next": 0}}[sys.argv[1]]
print(httpx.post("http://localhost:8800/_lab/faults", json=f).json())
