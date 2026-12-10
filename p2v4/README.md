# P2-V4 · Containers

**Stage 2: Automation and AI** · Lesson 16 of 88

> "It works on my machine" ends here. Put a small website in a container, run it, change it, break it, and troubleshoot it.

## Goal

Explain how containers differ from VMs, write a Dockerfile, build and run images, keep data in volumes, pin images from registries, and troubleshoot port problems.

## Before you start

- **Builds on:** P1-V4 (Compose in the lab), P1-V7 (troubleshooting ladder)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Deploy and troubleshoot a containerized application.**

Write a Dockerfile based on `nginx:1.27-alpine` that copies in your site. Build it as `lab-web:1.0`, run it on host port 8080, and prove it works with `curl` and `docker logs`.

Then cause both faults: a port conflict and a wrong port mapping. Record each error and how you fixed it. Commit the Dockerfile to your Git repository.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

The lesson's commands ran with Docker Engine 29.9 in an environment without access to Docker Hub, so a small locally built web server stood in for `nginx:1.27-alpine`. The error messages are exactly as Docker and `curl` print them. With the real nginx image, your access log lines also include the time.

`docker port <name>` shows each mapping as `80/tcp -> 0.0.0.0:8080`. If a newer stable nginx tag exists when you read this, use it; the point is to pin a specific version. Add yourself to the `docker` group only in the lab, and remember why that is a privilege decision.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V3](../p2v3/) · [All lessons](../README.md) · [P2-V5 →](../p2v5/)
