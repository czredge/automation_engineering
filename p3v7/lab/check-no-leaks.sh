#!/bin/bash
# Prove the token isn't anywhere it shouldn't be. Run as root; the token is read from stdin so it isn't in your history.
read -rsp "token: " TOKEN; echo
echo "journal matches:  $(journalctl --no-pager | grep -c -- "$TOKEN")"
echo "files containing: $(grep -rls -- "$TOKEN" /etc /opt /var/log /home /srv 2>/dev/null | wc -l)"
echo "process environments containing it: $(grep -ls -- "$TOKEN" /proc/[0-9]*/environ 2>/dev/null | wc -l)"
