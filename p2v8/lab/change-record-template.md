# Change record template

Copy the blank template for each change. The worked example below it follows the lesson.

---

## Blank template

**Change ID:** CHG-YYYY-NNN  **Owner:**  **Approver:**  **Planned window:**

### Summary
One sentence: what changes, on which system.

### Reason
Why the change is needed, and what happens if it isn't made.

### Impact and risk
- **Who or what is affected:**
- **Expected downtime:**
- **Risk:** what could go wrong, and how likely it is.
- **Rollback time:** how long it takes to get back to the current state.

### Before you start
- [ ] Approved by:
- [ ] Snapshot or backup taken:
- [ ] Rollback tested in the lab:

### Implementation
| # | Step | Command | Expected result |
|---|---|---|---|
| 1 |  |  |  |

### Verification
| # | Check | Command | Expected result | Evidence (paste output) |
|---|---|---|---|---|
| 1 |  |  |  |  |

**If any check fails: stop, and roll back.**

### Rollback
| # | Step | Command | Expected result |
|---|---|---|---|
| 1 |  |  |  |

### Result
Done / rolled back, with time, and a link to the ticket. Never paste passwords or keys here: say where the secret lives instead.

---

## Worked example: move lab-web into its container

**Change ID:** CHG-2026-014  **Owner:** alice  **Approver:** bob  **Planned window:** Tuesday 19:00–19:15

### Summary
Replace the nginx package on `lab-web` with the `lab-web:1.0` container built in P2-V4, publishing port 80.

### Reason
The container makes the site's configuration and content reproducible and versioned, and the same image runs everywhere.

### Impact and risk
- **Who or what is affected:** the lab website on port 80.
- **Expected downtime:** about two minutes, in the maintenance window.
- **Risk:** the container fails to start or serves the wrong content. Low: the image was tested in P2-V4.
- **Rollback time:** under two minutes.

### Before you start
- [ ] Approved by bob
- [ ] VM snapshot `before-chg-2026-014` taken
- [ ] Rollback tested in the lab

### Implementation
| # | Step | Command | Expected result |
|---|---|---|---|
| 1 | Confirm the current site works | `curl -s -o /dev/null -w '%{http_code}\n' http://localhost/` | `200` |
| 2 | Stop the nginx package | `sudo systemctl stop nginx` | no output; `systemctl is-active nginx` prints `inactive` |
| 3 | Keep it from starting at boot | `sudo systemctl disable nginx` | `Removed ... nginx.service` |
| 4 | Start the container | `docker run -d --name lab-web --restart unless-stopped -p 80:80 lab-web:1.0` | a container ID |

### Verification
| # | Check | Command | Expected result | Evidence (paste output) |
|---|---|---|---|---|
| 1 | Container is running | `docker ps --filter name=lab-web` | one line, status `Up` |  |
| 2 | Site answers | `curl -s -o /dev/null -w '%{http_code}\n' http://localhost/` | `200` |  |
| 3 | No errors in the container log | `docker logs lab-web` | no `[emerg]` or `[error]` lines |  |
| 4 | It survives a restart | `sudo reboot`, then checks 1 and 2 again | same results |  |

**If any check fails: stop, and roll back.**

### Rollback
| # | Step | Command | Expected result |
|---|---|---|---|
| 1 | Stop and remove the container | `docker stop lab-web && docker rm lab-web` | prints `lab-web` twice |
| 2 | Start the nginx package again | `sudo systemctl enable --now nginx` | `systemctl is-active nginx` prints `active` |
| 3 | Confirm the site | `curl -s -o /dev/null -w '%{http_code}\n' http://localhost/` | `200` |

### Result
Completed 19:06, all checks passed. Ticket: HD-1042.

The container publishes to port 80 here because the nginx package used port 80; P2-V4 used 8080 for practice. Names and times are fictional.
