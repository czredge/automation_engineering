# P1-V4 · Build Your Practice Lab

Stage 1 · Systems Foundations · Lesson 4 of 88

*Every automation in this course needs systems to talk to, and a safe place to get things wrong. Build a free Ubuntu VM, run a fictional help desk and team chat in it with Docker Compose, snapshot it, break it, and prove you can restore it.*

**Video:** this lesson's video is linked from chapter P1-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Create a VM, take a recovery snapshot, and test restoration, with the lab's help desk and chat services running in Docker Compose.

## Before you start

**Builds on:** P1-V1 to P1-V3

**Before you start:** Lab folder `p1v4`. Time: about 3–4 hours, most of it installing.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`compose.yaml`](compose.yaml)
- [`directory.sh`](directory.sh)
- [`make-secrets.sh`](make-secrets.sh)
- [`services/Dockerfile`](services/Dockerfile)
- [`services/chat.py`](services/chat.py)
- [`services/directory.py`](services/directory.py)
- [`services/requirements.txt`](services/requirements.txt)
- [`services/ticketing.py`](services/ticketing.py)
- [`smoke.py`](smoke.py)

## Steps

**Build**

1. Install VirtualBox (Hyper-V, VMware, UTM, or virt-manager work too), and create a VM called `lab-ubuntu`: Ubuntu Server 24.04 LTS, 2 CPUs, 4 GB of memory, a 25 GB disk, network NAT.
2. Install Ubuntu Server, update it, and install Docker Engine with the Compose plugin (docs.docker.com, "Install Docker Engine on Ubuntu"). Install nginx and Git too: later Stage 1 and 2 labs use nginx as their sample web service. 
```
sudo apt update && sudo apt full-upgrade -y
sudo apt install -y nginx git
```
3. Clone the lab repository (see *Getting the lab files*), and copy this lesson's folder to `~/practice-lab`, where later lessons expect it. It also has `directory.sh`, which starts the lab directory you need from Stage 3 on: 
```
cp -r ~/labs/automation_engineering/p1v4 ~/practice-lab && cd ~/practice-lab
```
4. Create the lab's fictional credentials, download the wheels for the image's Python, and start the services: 
```
./make-secrets.sh          # credentials in .env (mode 600), never in Git
pip download -d services/wheels -r services/requirements.txt \
    --python-version 3.12 --only-binary=:all: --platform manylinux2014_x86_64
docker compose up -d --build
docker compose ps          # both healthy
python3 smoke.py           # opens a ticket, posts to chat, reads both back
```
 Note the ticket number.
5. With both services healthy and the smoke test passing, take a snapshot called `lab-ready`, from the VirtualBox window or from your computer's command line: `VBoxManage snapshot lab-ubuntu take lab-ready`.

**Break**

1. Delete the data volumes, bring the services back, and check the ticket. It's gone: Compose rebuilds services from the file, not your data. 
```
docker compose down -v
docker compose up -d
python3 smoke.py --check 1     # 404
```

**Restore and verify**

1. Power off, and restore `lab-ready`: `VBoxManage controlvm lab-ubuntu poweroff`, then `VBoxManage snapshot lab-ubuntu restore lab-ready`. Start the VM, and check again: the ticket is back.
2. Keep the evidence in a notes file: your VM settings, the snapshot name, `docker compose ps` before the break, the 404 after it, and the passing check after the restore, each with the time. The Stage 1 project asks for it again.

## You're done when

- [ ] Your VM matches the settings above, and you've recorded them.
- [ ] Both services were healthy, the smoke test passed, and a snapshot called `lab-ready` exists.
- [ ] You have evidence that the ticket was gone after `down -v`, and back after the restore.

## If it doesn't work

- **The build fails with "No matching distribution found for pydantic-core".** The wheels were downloaded for your Python, not the image's. Download them with `--python-version 3.12`, as above. This is the mistake in the lesson's run.
- **VirtualBox says VT-x/AMD-V is not available.** Enable virtualization in your computer's firmware (BIOS/UEFI) settings.
- **Restore is greyed out.** The VM is still running. Power it off first.

## About this kit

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

### The lab directory (from Stage 3 on)

`directory.sh` starts the lab's directory service: fictional users and groups on port 8100, with its data in `/srv/auto-lab/data`. Run it once after each boot, then set the token in your shell:

```bash
~/practice-lab/directory.sh
export DIRECTORY_TOKEN="$(cat ~/.lab/directory-token)"
```

This is a kit addition, not shown in the P1-V4 video: `services/directory.py` is the course's own directory service, the version P6-V3 shows. It accepts the shared token the Stage 3 kits use, and the service accounts P6-V1 adds.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p1v3](../p1v3/) · [All lessons](../README.md) · [p1v5 →](../p1v5/)
