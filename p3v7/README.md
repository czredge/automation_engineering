# P3-V7 · Secrets and Credentials for Automation

Stage 3 · Automation Foundations · Lesson 38 of 88

*A scheduled job's API token sat in its service file, where any user on the machine could read it. Move it into an encrypted credential that's opened only for each run, prove it's nowhere else, then rotate it.*

**Video:** this lesson's video is linked from chapter P3-V7 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Move the script's credentials into a secret store, and prove they never appear in logs.

## Before you start

**Builds on:** P3-V5 (services), P3-V6 (the account sync), P1-V8 (users and permissions)

**Before you start:** Lab folder `p3v7`. Time: about 2–3 hours.

## Files

This folder holds:

- [`Sync-LabUsers.ps1`](Sync-LabUsers.ps1)
- [`WORKSHEET.md`](WORKSHEET.md)
- [`accounts-sync.first-try.service`](accounts-sync.first-try.service)
- [`accounts-sync.service`](accounts-sync.service)
- [`check-no-leaks.sh`](check-no-leaks.sh)
- [`new-hires.csv`](new-hires.csv)
- [`roles.psd1`](roles.psd1)

## Steps

1. As root on the lab VM, create the service account and an ordinary user, and install the script: 
```
useradd --system --shell /usr/sbin/nologin automation; useradd --create-home intern
install -d -o automation /opt/accounts && cp Sync-LabUsers.ps1 new-hires.csv roles.psd1 /opt/accounts/
```
2. Install `accounts-sync.first-try.service` with your lab token. As `intern`, find the token two ways: in the unit file, and with `systemctl show`.
3. List every place the token could end up: files, environment, command lines, shell history, logs, error messages, screenshots.
4. Store the token encrypted, typed or piped in, never on the command line. Then install the fixed unit and run it: 
```
read -rs TOKEN; printf '%s' "$TOKEN" | systemd-creds encrypt --name=directory-token - /etc/credstore.encrypted/directory-token; unset TOKEN
chmod 600 /etc/credstore.encrypted/directory-token
install -m 644 accounts-sync.service /etc/systemd/system/ && systemctl daemon-reload
systemctl start accounts-sync.service && journalctl -u accounts-sync.service -n 20
```
5. As `intern`, try the same two ways again. Then run `./check-no-leaks.sh`, and write down its three counts.
6. Rotate: get a new token, see the old one fail with 401, store the new one, and run again. Write down how long the service was broken, and how you'd shorten that next time.

## You're done when

- [ ] You found the token as `intern` with the first-try unit, and can't with the fixed one.
- [ ] `check-no-leaks.sh` finds the token nowhere: not in the journal, files, or process environments.
- [ ] You've rotated the token, and recorded how long the automation was broken.

## If it doesn't work

- **`LoadCredentialEncrypted=` fails.** It did on the recording lab's VM, which runs as a container, so this kit decrypts in `ExecStartPre` instead. On a normal VM, `LoadCredentialEncrypted=` is the simpler choice.
- **`systemd-creds` warns that its key isn't on encrypted media.** It still works. On a VM with a TPM, it can bind the credential to the TPM instead.
- **Your leak check finds the token in a process.** You passed it to the check through the environment. Pass it through standard input or a file.

## About this kit

Moves the account sync's API token out of the service file, into an encrypted credential that's decrypted only for each run, then proves it never shows up where it shouldn't, and rotates it.

```bash
# on the lab VM, as root
useradd --system --shell /usr/sbin/nologin automation; useradd --create-home intern
install -d -o automation /opt/accounts && cp Sync-LabUsers.ps1 new-hires.csv roles.psd1 /opt/accounts/
# store the token encrypted (typed or piped in, never on the command line)
read -rs TOKEN; printf '%s' "$TOKEN" | systemd-creds encrypt --name=directory-token - /etc/credstore.encrypted/directory-token; unset TOKEN
chmod 600 /etc/credstore.encrypted/directory-token
install -m 644 accounts-sync.service /etc/systemd/system/ && systemctl daemon-reload
systemctl start accounts-sync.service && journalctl -u accounts-sync.service -n 20
./check-no-leaks.sh
```

| File | What it is |
|---|---|
| `accounts-sync.first-try.service` | the first version: the token in an `Environment=` line, readable by every user |
| `accounts-sync.service` | decrypts the token into a private, per-run folder (`RuntimeDirectory`, mode 0700), removed after the run |
| `Sync-LabUsers.ps1` | reads the token from the file named in `DIRECTORY_TOKEN_FILE` |
| `check-no-leaks.sh` | searches the journal, files and process environments for the token |
| `WORKSHEET.md` | the task |

On a normal VM, `LoadCredentialEncrypted=directory-token` does the decrypt-and-private-folder part for you (`$CREDENTIALS_DIRECTORY`). It didn't work on the recording lab's VM, which runs as a container, so this kit decrypts in `ExecStartPre` instead. On Windows, the PowerShell SecretManagement module with a vault (SecretStore, Azure Key Vault, others) plays the same role; in a cloud, use its secret manager.

These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v6](../p3v6/) · [All lessons](../README.md) · [p3v8 →](../p3v8/)
