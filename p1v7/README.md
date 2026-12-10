# P1-V7 · Troubleshooting a Failed Connection

**Stage 1: Systems Foundations** · Lesson 7 of 88

> "It can't connect" is the most common ticket in IT. Diagnose a failed connection from the command line, one layer at a time, and prove the cause with a packet capture.

## Goal

Work through a failed connection from the bottom of the network stack to the top, read the errors that each layer gives, and confirm the cause from the packets themselves.

## Before you start

- **Builds on:** P1-V6 (addresses, gateway, DNS, ports)
- **Time:** about 2 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Diagnose a failed connection with command-line tools and packet capture.**

Break a connection on purpose in your lab VM and diagnose it. Add a hosts file entry so that `lab-web` points to `127.0.0.1`, and confirm that `curl` gets a response from nginx.

- **Fault one:** stop nginx. Run `curl` again while `tcpdump` captures the traffic. You should see a reset.
- **Fault two:** point `lab-web` at `203.0.113.99` instead. Use `getent` and `tcpdump` to find out why `curl` now hangs.

For each fault, record the symptom, the command that revealed the cause, the evidence, the fix, and how you verified it.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

For fault one, capture on the loopback interface (`sudo tcpdump -i lo port 80`), because `lab-web` points at `127.0.0.1`. The reset appears as `[R.]` in tcpdump's output. For fault two, `getent hosts lab-web` shows the wrong address straight away; capture on the VM's main interface (often `enp0s3`) or with `-i any`. With VirtualBox NAT, the connection usually times out; some setups report "No route to host". Either way, the cause is the hosts entry.

Afterwards, remove the test lines from `/etc/hosts`, start nginx again, and verify with `curl -I http://localhost`.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P1-V6](../p1v6/) · [All lessons](../README.md) · [P1-V8 →](../p1v8/)
