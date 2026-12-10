# Prompt template

Save prompts that work in a `prompts/` folder and reuse them. Not every prompt needs all five parts, but when an answer disappoints, one of them is usually missing.

---

## Blank template

**Goal:** what you want to achieve, who it's for, and what you'll do with the answer.

**Context:** the facts the model can't see: the environment, the exact evidence, and what you've already checked. Put pasted data between clear markers:

```
<evidence>
paste error messages, log lines or command output here (no secrets, keys or personal data)
</evidence>
```

**Constraints:** limits on the answer, such as read-only checks first, no new packages, and "if you're unsure, say so and ask for what's missing".

**Example:** one sample entry in exactly the shape you want back.

**Format:** the shape you can act on, such as a ranked table.

---

## Worked example: a script that fails only under cron

**The vague version** (gets a generic list):

> My script fails sometimes, why?

**The five-part version:**

> **Goal:** Help me find out why this script fails only when cron runs it, so I can fix it. I'm troubleshooting a lab VM, and I want hypotheses I can test.
>
> **Context:** Ubuntu 24.04. `kev_report.py` runs from alice's crontab at 2 a.m. and fails; run by hand from the project folder, it works. I have already checked that the file `kev_sample.json` exists in the project folder.
>
> ```
> <cron-log>
> ERROR could not load catalog from kev_sample.json: [Errno 2] No such file or directory: 'kev_sample.json'
> </cron-log>
> <manual-run>
> INFO loaded 6 entries from kev_sample.json
> </manual-run>
> ```
>
> **Constraints:** Suggest only read-only checks first, and don't change the system. Commands must work on Ubuntu 24.04 without installing new packages. If you're unsure, say so and ask for what's missing instead of guessing.
>
> **Example of one entry:** Hypothesis: the job runs as a different user. Evidence: the log line shows the user. Test: `grep CRON /var/log/syslog | tail -5`.
>
> **Format:** the top three hypotheses, ranked, as a table with columns Hypothesis, Evidence, Test command.

**What a good answer starts with:** cron starts jobs in the user's home folder, so the relative path `kev_sample.json` points to a file that isn't there. Test it: `cd ~ && python3 ~/stage1-project/kev_report.py kev_sample.json` fails the same way. A fix: use an absolute path, or `cd` into the project folder in the crontab line. P3-V3 fixes it for good by reading settings from a fixed place.

**Iterate:** run the test commands, paste the results back, and say what was wrong with any answer that missed, instead of starting over.
