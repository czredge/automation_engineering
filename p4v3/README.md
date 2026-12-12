# P4-V3 · Working with JSON and Schemas

Stage 4 · Apis and Integration · Lesson 42 of 88

*Map a help desk ticket to a chat message. The first try crashes on the most important ticket and posts "Assigned to: None". Then JSON Schema checks both sides: it stops a 6,900-character message, catches a future version of the help desk, and quietly skips date checks until one package is installed.*

**Video:** this lesson's video is linked from chapter P4-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Map a ticket from the help desk format to the chat format, and validate both with JSON Schema.

## Before you start

**Builds on:** P4-V1 (the help desk API), P2-V2 (JSON in Python)

**Before you start:** Lab folder `p4v3`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`chat-message.schema.json`](chat-message.schema.json)
- [`larkfield.py`](larkfield.py)
- [`map_ticket.py`](map_ticket.py)
- [`map_v1.py`](map_v1.py)
- [`seed.py`](seed.py)
- [`ticket-after-upgrade.json`](ticket-after-upgrade.json)
- [`ticket.schema.json`](ticket.schema.json)

## Steps

1. Install the packages, and seed three tickets (urgent; high with an assignee; high with a 6,700-character log): 
```
pip install requests jsonschema rfc3339-validator
python seed.py
```
2. Fetch one ticket and one chat message as JSON, and write the mapping table before any code: one row per chat field, its source, the rule, and what happens when the source is empty or unexpected.
3. Run the first try, and find both bugs: 
```
python map_v1.py 3 10 9
```
4. Write the two schemas: what you expect from the help desk, and what chat accepts. Then run the validated mapping, including the long ticket and the ticket from a future version: 
```
python map_ticket.py 3 9 10 11
python map_ticket.py --file ticket-after-upgrade.json
```
5. Make sure every rule can fail: one bad input per rule (a missing required field, an unknown priority, a wrong date format, a message that's too long), each rejected with the reason you expect.
6. Post the same tickets twice, and compare the URLs: 
```
python map_ticket.py 9 11 --post
```

## You're done when

- [ ] Your mapping table covers every chat field, including empty sources.
- [ ] Every validation rule has a bad input that it rejects, with the expected reason.
- [ ] Posting twice gives one message.

## If it doesn't work

- **A wrong date passes validation.** `jsonschema` checks `format: date-time` only when `rfc3339-validator` is installed in the Python you're using, with its own dependencies. Install it there, and check the rule fails.
- **The chat message says `None`.** A missing field, such as an assignee, was passed through. Give every empty source a rule in the mapping table.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p4v2](../p4v2/) · [All lessons](../README.md) · [p4v4 →](../p4v4/)
