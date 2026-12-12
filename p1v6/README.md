# P1-V6 · Addresses, Ports, and DNS

Stage 1 · Systems Foundations · Lesson 6 of 88

*An IP address, a gateway, DNS and open ports: four things every engineer checks first. Map them on your lab VM and work out its subnet.*

**Video:** this lesson's video is linked from chapter P1-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Map your lab VM's address, gateway, DNS server, and listening ports, then calculate its subnet.

## Before you start

**Builds on:** P1-V1 (the network part of a computer)

**Before you start:** Lab folder `p1v6`. Time: about 2 hours.

## Files

No files: this lab uses your own practice lab.

## Steps

**On your lab VM**

```
$ ip -4 addr show enp0s3 | grep inet
    inet 10.0.2.15/24 brd 10.0.2.255 scope global dynamic enp0s3
$ ip route | grep default
default via 10.0.2.2 dev enp0s3 proto dhcp ...
$ resolvectl status | grep 'DNS Servers'
    DNS Servers: 10.0.2.3
$ getent hosts example.com
$ sudo ss -ltnup
```
The values shown are VirtualBox NAT defaults; yours may differ. In the `ss` output, look for nginx on port 80 and the local DNS stub on `127.0.0.53:53`.

On Windows: `ipconfig /all` shows the address, gateway, and DNS servers. `nslookup example.com` does a lookup, and `Get-NetTCPConnection -State Listen` lists listening ports.

Then calculate: for `10.0.2.15/24`, the network address is `10.0.2.0`, the broadcast address is `10.0.2.255`, and there are 254 addresses for devices. Do the same for your own values.

## You're done when

- [ ] You've recorded your address, prefix, gateway, DNS server, and every listening port.
- [ ] You've worked out your network address, broadcast address, and number of device addresses.
- [ ] You can explain each listening port, or you've written it down as a question.

## If it doesn't work

- **`/etc/resolv.conf` says `127.0.0.53`.** That's Ubuntu's local resolver stub. `resolvectl status` shows the real upstream server.
- **`getent hosts` returns nothing.** The VM may have no internet access. Check the gateway first (P1-V7).

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p1v5](../p1v5/) · [All lessons](../README.md) · [p1v7 →](../p1v7/)
