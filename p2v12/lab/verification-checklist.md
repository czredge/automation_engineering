# Verification checklist

## The method

1. **Split** the explanation into separate, checkable claims. The conclusion is only as strong as its weakest claim.
2. **Check each claim against a primary source:** the documentation, the man page, the package manager, or the software itself. If the AI gave a source, open it and confirm it says what's claimed.
3. **Test it safely in the lab**, read-only, from a snapshot if anything could change.
4. **Mark each claim** confirmed, false or unverified, with the evidence.
5. **Write the corrected explanation**, with the evidence and where the original came from.

Watch for the usual failures: invented details, outdated facts, the wrong environment, and one false link in an otherwise true chain.

Before running an AI-suggested command: read it, look up any option you don't recognize, use a dry run where one exists, and be especially wary of `sudo`, `rm`, `chmod 777`, `curl` piped into a shell, and anything that disables a security control.

## Claim log template

| # | Claim | How I checked it | Evidence | Verdict |
|---|---|---|---|---|
| 1 |  |  |  | confirmed / false / unverified |

---

## Worked example: "cron can't find `ip`"

**The explanation as drafted:** on Ubuntu, cron can't find the `ip` command, because `ip` lives in `/usr/sbin` and cron's PATH doesn't include it.

Checked on Ubuntu 24.04 with cron `3.0pl1-184ubuntu2`.

| # | Claim | How I checked it | Evidence | Verdict |
|---|---|---|---|---|
| 1 | cron runs jobs with a minimal PATH | the cron program itself (the crontab man page doesn't document the value) | `strings /usr/sbin/cron \| grep '^/usr/bin:'` prints `/usr/bin:/bin` | confirmed |
| 2 | that PATH doesn't include `/usr/sbin` | same evidence as claim 1 | `/usr/bin:/bin` has no `/usr/sbin` | confirmed |
| 3 | on Ubuntu 24.04, `ip` lives only in `/usr/sbin` | the package manager, then a test with cron's PATH | `dpkg -S /bin/ip` says iproute2 installed it in `/bin`; `ls -ld /bin` shows `/bin` is a link to `usr/bin`; `env -i PATH=/usr/bin:/bin /bin/sh -c 'command -v ip; echo "exit=$?"'` prints `/usr/bin/ip` and `exit=0` | **false** |
| 4 | (control) a command that is only in `/usr/sbin` isn't found under cron | the same test with `useradd` | `env -i PATH=/usr/bin:/bin /bin/sh -c 'command -v useradd; echo "exit=$?"'` prints only `exit=127` | confirmed |

**Corrected explanation:** cron runs jobs with PATH set to `/usr/bin:/bin`. Commands that live only in `/usr/sbin`, such as `useradd`, won't be found. On Ubuntu 24.04, `ip` is in `/usr/bin`, so it is found.

**Where the original came from:** on older systems `ip` was in `/sbin`, which cron didn't search, so the pattern was real but applied to the wrong command on this system.
