# Lab: building a multi-step workflow

A laptop request with a manager's approval, in n8n: a form, a manager lookup, an approval email, a wait, then a ticket, a rejection, or an escalation if nobody answers.

```bash
# n8n needs DIRECTORY_TOKEN in its environment (the Code node calls the lab directory), plus an SMTP credential for Mailpit (localhost:1025, no TLS)
python build_laptop.py 2m          # manager has 2 minutes in the lab (3d in real life)
python submit_form.py aisha.bello 'Standard 14in' 'Battery lasts 40 minutes'     # or open http://localhost:5678/form/laptop-request
python mail.py 1                   # the manager's email, from Mailpit (web view: http://localhost:8025)
python click.py "<approve link>"   # what the manager sees when they click
python executions.py 3
```

| File | What it is |
|---|---|
| `laptop-request.json` | the workflow (import in the editor); credentials referenced, not included |
| `build_laptop.py` | creates it through n8n's API; the argument is how long the manager has (`2m`, `3d`) |
| `managers.js` | the Code node: looks up the requester in the directory and finds their department's manager |
| `submit_form.py`, `click.py` | fill in the form and click links in a real browser (Playwright) |
| `mail.py` | reads the lab mailbox |
| `WORKSHEET.md` | the task |

All people and data are fictional.
