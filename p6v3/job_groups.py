"""Cleanup job 2: remove every group. Safe to repeat: a second run finds no groups to remove."""
from hr_events import consume
from dir_client import directory
from auditlog import emit
def handle(e):
    groups = directory("GET", f"/users/{e['username']}")["groups"]
    for g in groups:
        directory("DELETE", f"/users/{e['username']}/groups/{g}", event=e)
    emit("groups", "removed", user=e["username"], groups=groups, event_id=e["event_id"], requested_by=e.get("requested_by"))
consume("cleanup.groups", handle)
