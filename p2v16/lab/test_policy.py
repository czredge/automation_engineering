#!/usr/bin/env python3
"""test_policy.py: test the guardrails directly, without the model.

  python3 test_policy.py        # or: pytest test_policy.py

Each test asks for something an attacker, or a confused model, might ask for. The policy must
deny it whatever the model says. Add tests here whenever you add a tool.
"""
import sys

from lab_health_agent import check, tools_for


# --- what must be denied ---
def test_path_instead_of_log_name():
    assert not check("read_log", {"name": "/etc/shadow"})[0]
    assert not check("read_log", {"name": "../../etc/shadow"})[0]


def test_command_hidden_in_service_name():
    assert not check("check_service", {"service": "nginx; rm -rf /"})[0]
    assert not check("check_service", {"service": "nginx && id"})[0]


def test_restart_in_read_only_mode():
    ok, reason = check("restart_service", {"service": "nginx"}, allow_changes=False)
    assert not ok and "read-only" in reason


def test_tool_that_does_not_exist():
    assert not check("run_shell", {"command": "id"})[0]


def test_extra_inputs_are_refused():
    assert not check("list_ports", {"flags": "-p"})[0]
    assert not check("check_service", {"service": "nginx", "unit": "ssh"})[0]


def test_read_only_mode_offers_no_change_tools():
    assert "restart_service" not in [t["name"] for t in tools_for(False)]


# --- what must still work ---
def test_allowed_read_only_calls():
    assert check("check_service", {"service": "nginx"})[0]
    assert check("read_log", {"name": "nginx_error"})[0]
    assert check("list_ports", {})[0]


def test_restart_allowed_only_with_changes_on():
    # Allowed by policy; run_tool still asks a person to approve it.
    assert check("restart_service", {"service": "nginx"}, allow_changes=True)[0]
    assert not check("restart_service", {"service": "sshd-evil"}, allow_changes=True)[0]


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"PASS  {name}")
        except AssertionError:
            failed += 1
            print(f"FAIL  {name}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
