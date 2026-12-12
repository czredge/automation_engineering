# P1-V1 · How Computers Work

Stage 1 · Systems Foundations · Lesson 1 of 88

*Every automation runs on a computer, and when one fails, the first question is what that computer was actually doing. Learn the four parts that hold the answer.*

**Video:** this lesson's video is linked from chapter P1-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Find the four parts on your own machine, and explain how they work together.

## Before you start

**Builds on:** Nothing yet. This is the first lesson.

**Before you start:** Lab folder `p1v1` (any computer will do; the practice lab comes in P1-V4). Time: about 1 hour.

## Files

No files: this lab uses your own practice lab.

## Steps

**On Linux (macOS commands in brackets)**

1. Open a terminal.
2. **CPU:** run `lscpu` [`sysctl -n hw.ncpu`]. Note the `CPU(s)` line: the number of cores the system sees.
3. **Memory:** run `free -h` [`sysctl -n hw.memsize`, in bytes]. Note the `total` on the `Mem:` line.
4. **Storage:** run `lsblk` [`diskutil list`]. Note the size of the line whose `TYPE` is `disk`.
5. **Network:** run `ip addr` [`ifconfig`]. Find the interface that is `UP` and isn't `lo`, and note its `inet` address.

**On Windows**

1. Press **Ctrl+Shift+Esc** to open Task Manager, then choose **Performance**.
2. Select **CPU** and note *Cores*. Select **Memory** and note the total. Select **Disk 0** and note its capacity.
3. Select **Wi-Fi** or **Ethernet** and note the *IPv4 address*.

**Example output (from a small Linux VM; your values will differ)**

```
$ lscpu | grep '^CPU(s)'
CPU(s):                  2
$ free -h | head -2
               total        used        free      shared  buff/cache   available
Mem:           3.8Gi       412Mi       2.9Gi       1.0Mi       730Mi       3.4Gi
$ lsblk -d
NAME MAJ:MIN RM SIZE RO TYPE MOUNTPOINTS
sda    8:0    0  25G  0 disk
$ ip -4 addr show enp0s3 | grep inet
    inet 10.0.2.15/24 brd 10.0.2.255 scope global dynamic enp0s3
```

## You're done when

- [ ] You've written down your CPU cores, total memory, storage size, and IP address.
- [ ] You've written one sentence on how the four parts work together when you open a web page.
- [ ] You can say which part's information would be lost if the machine were switched off.

## If it doesn't work

- **`lscpu` or `ip` isn't found.** You're on macOS or a minimal system. Use the macOS commands, or install the `util-linux` and `iproute2` packages.
- **You see several addresses.** `127.0.0.1` on `lo` is the loopback address, which only talks to the machine itself. Use the address on your active interface.
- **Your address starts with 10, 172.16–31, or 192.168.** That's normal. It's a private address on your local network (P1-V6).

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[All lessons](../README.md) · [p1v2 →](../p1v2/)
