# P1-V3 · Files, Processes, and Services Explained

Stage 1 · Systems Foundations · Lesson 3 of 88

*Files, processes and services look alike until something breaks. Trace one application from its executable file to an always-on service.*

**Video:** this lesson's video is linked from chapter P1-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Trace one application from executable to running service.

## Before you start

**Builds on:** P1-V2 (processes, PIDs and users)

**Before you start:** Lab folder `p1v3` (needs a running service: best done after P1-V4, in your lab VM). Time: about 1.5 hours.

## Files

No files: this lab uses your own practice lab.

## Steps

**Best done after P1-V4.** This lab works on any computer that already runs nginx or, on Windows, the Print Spooler service. If you don't have nginx yet, don't install it on your everyday computer. The next lesson, P1-V4, builds your practice lab and installs nginx in it. Watch this lesson now, then come back and do this lab in your new lab VM.

**On Linux (nginx)**

1. Show the service's state, unit file, and main PID: `systemctl status nginx`. The `Loaded:` line names the unit file; `Main PID:` is the master process.
2. Read the definition: `systemctl cat nginx`. Find `ExecStart`, the program it runs.
3. Check the file and its owner: `ls -l /usr/sbin/nginx`. Expect `-rwxr-xr-x 1 root root`.
4. List its processes and their users:
 
```
$ ps -o pid,ppid,user,cmd -C nginx
    PID    PPID USER     CMD
    731       1 root     nginx: master process /usr/sbin/nginx ...
    733     731 www-data nginx: worker process
```
5. Find its port: `sudo ss -ltnp | grep nginx`. Expect it listening on port 80.
6. Check that it starts at boot: `systemctl is-enabled nginx` prints `enabled`.

**On Windows (Print Spooler)**

```
Get-CimInstance Win32_Service -Filter "Name='Spooler'" |
  Select-Object Name, StartMode, PathName, ProcessId, StartName
(Get-Acl C:\Windows\System32\spoolsv.exe).Owner
```
The path is `C:\Windows\System32\spoolsv.exe` and the account is usually `LocalSystem`.

Then draw the chain: service → definition → file → process → port. Use your own PIDs.

## You're done when

- [ ] You've recorded the service name, startup type, executable path, file owner, PID, and account.
- [ ] You've drawn the chain from service to port.

## If it doesn't work

- **`ss` shows no process names.** Run it with `sudo`. Root-owned sockets are hidden from normal users.
- **Workers run as `nginx`, not `www-data`.** You're on a Red Hat-based system. The worker account name differs by distribution.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p1v2](../p1v2/) · [All lessons](../README.md) · [p1v4 →](../p1v4/)
