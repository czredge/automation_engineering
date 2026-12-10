# Lab: testing integrations

Tests for a small integration (`notify.py`: fetch a ticket, map it, post it to chat, retry when chat fails), run against mocked APIs, plus contract tests that check the mocks still match the real lab APIs.

```bash
pip install requests pytest responses jsonschema rfc3339-validator
python -m pytest -v                         # mocked: no network needed, runs in well under a second
python -m pytest -m live -o addopts=''      # contract tests against the lab's help desk and chat
```

| File | What it is |
|---|---|
| `notify.py` | the integration under test |
| `tests/test_notify.py` | happy paths, chat down then up, chat down for good, a timeout, a 422 that must not be retried |
| `tests/test_contract.py` | the recorded fixture matches our schema; the real APIs still return the same shape |
| `tests/fixtures/ticket-9.json` | a ticket recorded from the real API |
| `pytest.ini` | live tests are skipped unless asked for |
| `WORKSHEET.md` | the task |

`responses` blocks every request you didn't mock, so a test can never reach a real system by accident. All data is fictional.
