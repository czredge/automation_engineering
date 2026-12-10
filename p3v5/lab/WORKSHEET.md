# Worksheet: on a schedule, and on demand

1. Install the units. When does the timer run next? Check the expression with `systemd-analyze calendar`.
2. Start the service by hand. Read the journal: did it send, and why or why not?
3. Install the first-try import service, drop an export in the inbox, and count the emails in Mailpit. Explain what happened.
4. Install the fixed version and try again. Where did the file go?
5. What does `Persistent=true` do if the machine is off on Monday at 07:00? How would you get the same with cron, and with Windows Task Scheduler?
