# Lab: code or low-code?

Two pieces of evidence and one decision table.

```bash
# 1. the same change, two ways, in Git
mkdir repo && cd repo && git init
cp ../path/to/bridge.py . && python ../export_wf.py "Ticket to chat" ticket-to-chat.json && git add -A && git commit -m "both versions"
# change the chat text in bridge.py; then in n8n (editor, or python ../change_n8n.py); export again
git diff --stat; git diff

# 2. five requests, the team's rules
python decide.py
```

| File | What it is |
|---|---|
| `export_wf.py` | exports an n8n workflow as JSON for Git |
| `change_n8n.py` | makes the same text change in the n8n workflow |
| `requests.yaml` | five fictional requests: who maintains it, volume, logic, risk, how often it changes |
| `decide.py` | applies the rules and prints a choice with reasons |
| `WORKSHEET.md` | the task |
