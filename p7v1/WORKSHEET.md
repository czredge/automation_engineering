# Worksheet: structured output

**Task:** make a local model classify tickets into a fixed schema, and reject any reply that breaks it.

1. Write the schema: the fields, the allowed values, what's required.
2. Ask for JSON and validate every reply. Count the failures by kind.
3. Put the allowed values in the prompt. Retry once with the validation error. Send what still fails to a person.
4. Try structured output (the server forces the schema). What problems disappear, and which ones can't?
5. Compare the valid answers with what a person would say for at least 10 tickets. Write down the ones that are valid but wrong.
6. If you can, repeat steps 2 to 5 with a real local model and compare.

**Hand in:** the schema, the failure counts before and after, and your list of valid-but-wrong answers.
