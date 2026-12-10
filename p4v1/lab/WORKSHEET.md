# Worksheet: talk to an API

1. Open the API docs (`/docs` or `/openapi.json`). List every path and method. Which one closes a ticket?
2. Create a ticket with curl, leaving out the `Content-Type` header. What status code and message do you get, and why?
3. Create, read, update and close a ticket with curl. Write down the status code of each step.
4. Make the API return 401, 404, 405 and 422 on purpose. For each, write one sentence: whose mistake was it, and how would a script tell?
5. Run `tickets.py`. What does `raise_for_status()` do with the 404? Why is that better than checking `r.json()` and carrying on?
