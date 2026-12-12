# Worksheet: the token never shows

1. Install the first-try unit with your lab token. As `intern`, find the token two different ways.
2. List every place the token could end up: files, environment, command lines, shell history, logs, error messages, screenshots.
3. Store it with `systemd-creds encrypt`, install the fixed unit, and run it. As `intern`, try the same two ways again.
4. Run `check-no-leaks.sh`. Write down the three counts.
5. Rotate: get a new token, see the old one fail with 401, store the new one, and run again. How long was the service broken, and how would you shorten that next time?
