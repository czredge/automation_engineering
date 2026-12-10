"""Cleanup job 2: remove every group. Safe to repeat: a second run finds no groups to remove."""
from hr_events import consume
from dir_client import directory
def handle(e):
    groups = directory("GET", f"/users/{e['username']}")["groups"]
    for g in groups:
        directory("DELETE", f"/users/{e['username']}/groups/{g}")
    print(f"[groups]  {e['event_id']}: removed {groups or 'nothing (no groups left)'}", flush=True)
consume("cleanup.groups", handle)
