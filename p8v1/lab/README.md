# Lab: discovery, finding the real problem

A department asks for a solution ("build us an AI chatbot"). Find the problem before anyone builds anything.

```bash
cat brief.md                                   # the request, and who to interview
ls roles/                                      # one card per person: a colleague plays each role (or use an AI chat, giving it only that card)
python timeline.py starters.csv                # check what people said against the People team's export
mmdc -i current_state.mmd -o current_state.png -w 2400 -b white -c mermaid.json   # render the process map (Mermaid CLI)
```

**Steps**
1. Interview the sponsor, the person who does the work, the team that receives it, and a customer of the process. Use `questions.md`. Write quotes and numbers.
2. Draw the current-state map from what you heard: who does what, in what order, where it waits.
3. Check every claim you can against data. Mark numbers as "said" or "measured".
4. Write the pain points (with numbers), the constraints, and one sentence for the real problem.

`example_notes.md` and `current_state.mmd` are one worked answer; write your own first.

**What the data showed here**: IT hears about a new starter 2 working days before the start (the offer was accepted 21 before); laptops were ready on day one for 14 of 40; 128 access tickets in the first week. The chatbot wouldn't change any of it.

The map files are Mermaid; `mmdc` is the Mermaid CLI (`npm install -g @mermaid-js/mermaid-cli`), or paste them into any Mermaid editor. All people, names and numbers are fictional.
