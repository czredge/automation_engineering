# Worksheet: map three systems

1. Write a mapping table: each directory field, which system it comes from, the expression, and what happens when the source is empty or odd.
2. Run the first mapping. Which records were created, and which went to "needs a person"? For each, say whose data is wrong: HR's, facilities', or the mapping's.
3. Fix the accents. Why does `José` need `normalize('NFD')` before the directory will accept it?
4. Run it again after facilities adds Grace's badge. Every create returns 409. Which of those are fine, and which one is a different person with the same name?
5. Names aren't identifiers. What would you ask the directory team to store so the import can tell people apart?
6. Where should the department code table live, so that HR can change it without editing the workflow?
