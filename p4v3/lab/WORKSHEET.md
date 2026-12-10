# Worksheet: map it, then prove it

1. Fetch one ticket and one chat message as JSON. Write a mapping table: each chat field, where it comes from, and what happens when the source is empty.
2. Run `map_v1.py` on tickets 3, 10 and 9. Find both bugs. Which one would you have noticed in production, and how late?
3. Write the two schemas. Which rules come from the other system's documentation, and which are your own expectations?
4. Run `map_ticket.py` on the long ticket before and after adding the length limit. Why is it better to fail before posting than to get a 422 from chat?
5. Validate `ticket-after-upgrade.json`. Then remove `rfc3339-validator` and validate again. What changed, and what does that tell you about trusting a validator?
6. Post the same ticket twice. Why is there only one message?
