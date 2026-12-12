"""Revoke an access token (RFC 7009). python revoke_token.py <token>   (here: the one from the chat message)"""
import re, sys, requests
tok = sys.argv[1]
print(requests.post("http://localhost:8200/oauth/revoke", data={"token": tok}).status_code, "revoked", tok[:6] + "...")
