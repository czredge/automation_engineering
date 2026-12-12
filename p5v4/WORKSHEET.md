# Worksheet: fail loudly, recover cleanly

1. Break chat and create an urgent ticket. Where is the failure recorded, and who was told?
2. Build the error workflow and point your workflows at it. Make it fail again. Did you get an alert? If not, find out why from n8n's log.
3. When chat is the thing that's broken, what happens to an alert sent to chat? Why does the email still arrive?
4. Fix chat and retry the failed runs. Check that each ticket got exactly one chat message and its link.
5. Retry the very first failed run (the one from the signature bug). Why does it fail again? How would you recover that ticket instead?
6. Write the runbook section for "Ticket to chat failed": how you'll know, what to check, how to retry, and what not to retry.
