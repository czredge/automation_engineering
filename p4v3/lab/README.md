# Lab: working with JSON and schemas

Maps a help desk ticket to a chat message, and checks both sides against a JSON Schema: what we expect to receive, and what the other system accepts.

```bash
pip install requests jsonschema rfc3339-validator   # rfc3339-validator: without it, "format": "date-time" is silently not checked
python seed.py                                       # three tickets: urgent, high with an assignee, high with a 6,700-character log
python map_v1.py 3 10 9                              # the first try
python map_ticket.py 3 9 10 11                       # validated mapping (prints only)
python map_ticket.py --file ticket-after-upgrade.json
python map_ticket.py 9 11 --post                     # post to chat; run it twice and compare the URLs
```

| File | What it is |
|---|---|
| `larkfield.py` | small clients for the lab's help desk (OAuth) and chat APIs |
| `ticket.schema.json` | what the integration expects from the help desk |
| `chat-message.schema.json` | what the chat API accepts, plus the idempotency key |
| `map_v1.py` | the first try, with two bugs |
| `map_ticket.py` | validated mapping: input check, mapping table, length limit, output check, optional post |
| `ticket-after-upgrade.json` | a ticket as a future help desk version might send it |
| `WORKSHEET.md` | the task |

The lab services run on `localhost` (help desk 8200, chat 8300). All names and data are fictional.
