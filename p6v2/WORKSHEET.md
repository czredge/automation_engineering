# Worksheet: token and scope hygiene

**Task:** reduce an integration to the minimum scopes, and revoke a leaked token in the lab.

1. List every call each automation makes to the help desk, and the scope each call needs (`hd_inventory.py`).
2. Give each automation its own client with only those scopes. Make it ask for exactly those scopes.
3. Prove each one still works, and that it is refused something it doesn't need.
4. Retire the shared client. Show from the auth log that nothing used it after the switch.
5. Leak drill: paste a token and a secret somewhere they shouldn't be, find them with a scan, revoke the token, rotate the secret, and show both stop working. Time it.
6. Write two sentences: why does an access token expire after five minutes, and why doesn't a client-credentials client get a refresh token?

**Hand in:** the inventory, the client list, the drill's output with times, and the scope review.
