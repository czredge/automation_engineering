# Lab: prompts that get testable answers

| File | What it is |
|---|---|
| `prompt-template.md` | the five-part template (goal, context, constraints, examples, format), then the lesson's worked example: the KEV report that fails only under cron |

To reproduce the lesson's problem, schedule `kev_report.py` from P2-V2 in your crontab with a relative path, such as `*/2 * * * * python3 kev_report.py kev_sample.json >> ~/kev.log 2>&1`, and read the log. Remove the line afterwards with `crontab -e`. Write the vague prompt first, then the five-part one, and compare the answers. Never paste secrets, keys or personal data into a prompt.
