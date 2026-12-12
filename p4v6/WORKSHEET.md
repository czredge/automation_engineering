# Worksheet: an API other automations can trust

1. Run `assets_v1.py`. Ask for an asset that doesn't exist. What status code and body come back, and why is that a problem for the caller?
2. Send `owner=x' OR '1'='1` to v1. How many assets come back? Explain in one sentence why.
3. Run `assets_api.py`. Repeat both requests, and try one with no key and one with a lowercase tag. Write down each status code and what it tells the caller.
4. Remove the `pattern` from the `owner` query parameter and send the injection again. What protects you now?
5. Try to change an owner with the helpdesk-bot key, then with the onboarding key.
6. Open `/docs`. What would another team need from it before calling your API? What's missing?
