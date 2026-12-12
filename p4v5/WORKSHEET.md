# Worksheet: trust nothing you didn't check

1. Run `receiver_v1.py` and send it a forged event with curl. What would a real automation have done with it?
2. Switch to `receiver_v2.py`. Send the forgery again, then change one character of a real delivery (`replay.py tamper`). Why must the signature be computed over the raw bytes, not over the parsed JSON?
3. Replay a real delivery unchanged against v2. Why is it accepted, and why is that a problem?
4. Switch to `receiver.py`. Replay it now, and again after five minutes. Which check stopped each one?
5. Stop the receiver, create two tickets, start it, create one more. Run a reconcile that starts from the newest event. What does it miss? Then run `reconcile.py`.
6. Write down: what happens to your webhook secret if it leaks, and how would you rotate it without losing events?
