# Worksheet: build your automation practice lab

**Task:** create a VM, take a recovery snapshot, and test restoration, with the lab's help desk and chat services running in Docker Compose.

1. Create the VM (2 CPUs, 4 GB, 25 GB, NAT), install Ubuntu Server and Docker Engine with Compose.
2. Start the services; `docker compose ps` shows both healthy; `python3 smoke.py` passes. Note the ticket number.
3. Take a snapshot called `lab-ready`.
4. Break it with `docker compose down -v`, bring the services back, and show the ticket is gone.
5. Restore `lab-ready` and show the ticket is back.

**Record:** VM settings, snapshot name, `docker compose ps` output, and the before/after/restored ticket checks.
