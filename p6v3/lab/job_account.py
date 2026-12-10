"""Cleanup job 1: disable the account. Safe to repeat: disabling a disabled account changes nothing."""
from hr_events import consume
from dir_client import directory
from auditlog import emit
def handle(e):
    before = directory("GET", f"/users/{e['username']}")["enabled"]
    directory("PATCH", f"/users/{e['username']}", event=e, json={"enabled": False})
    emit("account", "disabled" if before else "already disabled", user=e["username"], event_id=e["event_id"], requested_by=e.get("requested_by"))
consume("cleanup.account", handle)
