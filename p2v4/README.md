# P2-V4 · Containers

Stage 2 · Automation and Ai · Lesson 16 of 88

*"It works on my machine" ends here. Put a small website in a container, run it, change it, break it, and troubleshoot it.*

**Video:** this lesson's video is linked from chapter P2-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Deploy `lab-web` in a container, then cause and fix two faults.

## Before you start

**Builds on:** P1-V4 (Compose in the lab), P1-V7 (troubleshooting ladder)

**Before you start:** Lab folder `p2v4`. Time: about 3 hours.

## Files

This folder holds:

- [`Dockerfile`](Dockerfile)
- [`site/index.html`](site/index.html)

## Steps

1. Install Docker: `sudo apt install -y docker.io`, then `sudo usermod -aG docker $USER`, and log out and back in.
2. Write a `Dockerfile` next to a `site/` folder holding your page. Pin a version tag; if a newer stable nginx tag exists, use it:
 
```
FROM nginx:1.27-alpine
COPY site/ /usr/share/nginx/html/
```
3. Build, run, and prove it works:
 
```
docker build -t lab-web:1.0 .
docker run -d --name lab-web -p 8080:80 lab-web:1.0
curl -I http://localhost:8080        # HTTP/1.1 200 OK
docker logs lab-web                  # your request appears
```
4. Fault 1, port conflict: start a second container on the same port: `docker run -d --name lab-web2 -p 8080:80 lab-web:1.0`. Record the error: `Bind for 0.0.0.0:8080 failed: port is already allocated`. Remove it with `docker rm lab-web2`.
5. Fault 2, wrong mapping: `docker rm -f lab-web`, then run it with `-p 8080:8080`. `curl http://localhost:8080` fails with `Recv failure: Connection reset by peer`. Check `docker port lab-web`, then fix the mapping to `8080:80`.
6. Commit the Dockerfile to your repository.

## You're done when

- [ ] `curl` returns 200 from port 8080, and the request appears in `docker logs`.
- [ ] You've recorded both errors, their causes, and the fixes.

## If it doesn't work

- **`permission denied` on the Docker socket.** Log out and back in after joining the `docker` group, or use `sudo` for now.
- **The image pull fails.** Docker Hub limits anonymous pulls. Wait, or sign in with `docker login`.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v3](../p2v3/) · [All lessons](../README.md) · [p2v5 →](../p2v5/)
