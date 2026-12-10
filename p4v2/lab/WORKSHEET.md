# Worksheet: tokens that expire

1. Request a token for `report-bot` with curl. What's in the response? How long is it valid, and with which scope?
2. Use that token to change a ticket. What status code do you get, and what does it tell you? Then ask for a scope the client doesn't have.
3. Run `slow_export.py` with 30-second tokens. On which ticket does it fail, and why there?
4. Run `helpdesk_client.py`. When does it get a new token, and why 10 seconds early?
5. Compare an API key, a bearer token from OAuth, and a password: which can expire on its own, which can be limited by scope, and which would you rather lose?
