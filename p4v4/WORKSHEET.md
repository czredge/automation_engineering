# Worksheet: every ticket, exactly once

1. Run `export_v1.py`. How many tickets? What in the response told you there were more?
2. Run `export_v2.py`. Count the requests it makes for 491 tickets. Why did it stop, and what did the 429 response's headers say?
3. Run `export.py` right after. How long did it wait, and why that long?
4. Inject three 503s, then a 12-second delay. Write down each retry and its wait. Why add random jitter to the waits?
5. A timed-out GET is safe to retry. Is a timed-out POST that creates a ticket? What would you need to make it safe?
6. Explain in two sentences why cursor pagination can't skip or repeat a ticket when new tickets arrive during the export, and offset pagination (`?page=3`) can.
