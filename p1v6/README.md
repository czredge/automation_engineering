# P1-V6 · Addresses, Ports, and DNS

**Stage 1: Systems Foundations** · Lesson 6 of 88

> An IP address, a gateway, DNS and open ports: four things every engineer checks first. Map them on your lab VM and work out its subnet.

## Goal

Explain network layers, IP addresses and subnets, routing through a gateway, ports with TCP and UDP, DHCP and DNS, and find each of them on a real machine.

## Before you start

- **Builds on:** P1-V1 (the network part of a computer)
- **Time:** about 2 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Map the lab VM's address, gateway, DNS server, and listening ports; calculate its subnet.**

Run `ip addr`, `ip route` and `resolvectl status` to find the VM's address, gateway and DNS server. Look up a name with `getent hosts`, and list listening ports with `ss`. On Windows, `ipconfig /all` and `nslookup` show the same details.

Record what you find. Then work out your subnet's network address and how many devices it can hold.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

With VirtualBox NAT, you will typically see the address `10.0.2.15/24`, gateway `10.0.2.2` and DNS server `10.0.2.3`; other hypervisors and modes give different values. On Ubuntu, `/etc/resolv.conf` shows `127.0.0.53`, which is the local systemd-resolved service; `resolvectl status` shows the real upstream server. `sudo ss -ltnp` lists listening TCP ports with the program behind each; the lab's help desk and chat should appear on `127.0.0.1:8200` and `127.0.0.1:8300`.

For a `/24` network such as `10.0.2.0/24`, the network address is `10.0.2.0`, the broadcast address is `10.0.2.255`, and 254 addresses are left for devices.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P1-V5](../p1v5/) · [All lessons](../README.md) · [P1-V7 →](../p1v7/)
