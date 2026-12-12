#!/bin/sh
# Prints an access token for the lab help desk API (how this works is the next lesson's topic).
# The client secret comes from a protected file, never from the command line.
SECRET=$(python3 -c 'import json, os; print(json.load(open(os.path.expanduser("~/.lab/ticketing-clients.json")))["integration"]["secret"])')
curl -s -X POST localhost:8200/oauth/token -d grant_type=client_credentials -d client_id=integration --data-urlencode "client_secret=$SECRET" \
  | python3 -c 'import json, sys; print(json.load(sys.stdin)["access_token"])'
