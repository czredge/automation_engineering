# Lab: deploying automations in containers

The access-request workers (provisioner and auditor) from the stage 5 project, packaged as one image and run as two services with Docker Compose.

```bash
cd app
pip download --only-binary=:all: --python-version 3.12 --platform manylinux2014_x86_64 --implementation cp -d wheels -r requirements.txt
docker build -t localhost:5000/access-workers:1.0 .          # installs only from ./wheels: no internet needed at build time
cd .. && docker compose up -d && docker compose ps            # both should say (healthy)
docker inspect access-provisioner-1 --format '{{json .State.Health.Log}}'
```

What's in it:
- **Config from the environment**, secrets as files (`/run/secrets/...`), defaults for running outside a container.
- **A non-root user** (uid and gid 10001). The host's secret files are readable by a group with the same gid, and nobody else.
- **A health check that means something**: the worker touches a heartbeat file only while its broker connection works; `health.py` fails if it's older than 30 seconds.
- **`restart: unless-stopped`**: the workers come back after a crash, a broker outage, or the Docker daemon restarting.
- **The audit trail on a volume** (`/srv/auto-lab/data/access-audit`), not inside the container.

## What went wrong in the video

1. The provisioner crash-looped: `PermissionError` on its secret. The files were readable by root only, and the container runs as uid 10001. Fix: a group with the container's gid, mode 640.
2. The auditor wrote its database inside the container. A routine `--force-recreate` deleted request AR-65's trail. `verify.py` caught it; the gap is recorded with `note.py`, and the database now lives on a volume.
3. `verify.py` (now aware of leavers) also found a disabled account with VPN access: onboarding had been giving groups back to disabled accounts. Onboarding now skips them.

The lab can't reach Docker Hub, so its `ubuntu:24.04` was built locally with debootstrap. Elsewhere, `docker pull ubuntu:24.04` gives you the same thing.
