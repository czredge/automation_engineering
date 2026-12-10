"""Cleanup job 1: disable the account. Safe to repeat: disabling a disabled account changes nothing."""
from hr_events import consume
from dir_client import directory
def handle(e):
    before = directory("GET", f"/users/{e['username']}")["enabled"]
    directory("PATCH", f"/users/{e['username']}", json={"enabled": False})
    print(f"[account] {e['event_id']}: {e['username']} disabled" + ("" if before else " (already was)"), flush=True)
consume("cleanup.account", handle)
