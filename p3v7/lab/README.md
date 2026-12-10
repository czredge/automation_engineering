# Lab: secrets and credentials for automation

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
