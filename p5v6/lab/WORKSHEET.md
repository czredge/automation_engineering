# Worksheet: one event, three jobs

1. Is "employee.left" an event or a command? What's the difference for the sender, and for the three jobs?
2. Start the three jobs and publish a leaver. In what order did the jobs finish? Does the order matter here?
3. Send the same event again. Which jobs were fine, and why? What did the assets job do?
4. Switch to the fixed assets job. Send the same event again, then a new event for the same person. Why does the job need both checks?
5. The fixed job creates the ticket, then records it. What happens if it crashes in between? Which is worse here: a rare duplicate ticket, or a lost one?
6. HR later sends "employee.rehired" for the same person. What could go wrong if that event is processed before "employee.left"? How would you guard against it?
