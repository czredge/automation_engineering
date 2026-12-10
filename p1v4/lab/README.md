# Lab: build your automation practice lab

One Ubuntu Server VM with a snapshot you can restore, and inside it, the fictional help desk and chat services every later lesson uses, run with Docker Compose.

**1. The VM** (VirtualBox, free; Hyper-V, VMware, UTM or virt-manager work too)
- Ubuntu Server, 2 CPUs, 4 GB memory, 25 GB disk, NAT. Install, update, and install Docker Engine with the Compose plugin (docs.docker.com, "Install Docker Engine on Ubuntu").
- Snapshots from the host: `VBoxManage snapshot lab-ubuntu take lab-ready`; to restore, power off first: `VBoxManage controlvm lab-ubuntu poweroff` then `VBoxManage snapshot lab-ubuntu restore lab-ready`.

**2. The services** (inside the VM, in this folder)
```bash
./make-secrets.sh                                    # the lab's fictional credentials, in .env (mode 600), never in git
pip download -d services/wheels -r services/requirements.txt \
    --python-version 3.12 --only-binary=:all: --platform manylinux2014_x86_64   # wheels for the image's Python, not yours
docker compose up -d --build
docker compose ps                                    # both healthy
python3 smoke.py                                     # open a ticket, post to chat, read both back
```
Help desk docs: http://localhost:8200/docs · chat docs: http://localhost:8300/docs (inside the VM only).

**3. Snapshot, break, restore**
- With both services healthy and the smoke test passing, take the `lab-ready` snapshot.
- Break it: `docker compose down -v` deletes the data volumes. `docker compose up -d` brings the services back, but `python3 smoke.py --check 1` says 404: Compose rebuilds services from the file, not your data.
- Restore `lab-ready`, start the VM, and check again: the ticket is back.

**What went wrong in the video:** the first build failed with "No matching distribution found for pydantic-core": the wheels were downloaded for the host's Python 3.13, and the image has Python 3.12. Download them for the image's Python.

**Lab rules:** only systems you own or are allowed to use; fictional data only; credentials in `.env`, never in files you share; write down what you built.
