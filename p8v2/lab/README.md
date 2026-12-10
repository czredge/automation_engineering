# Lab: scoping and success measures

Turn the discovery into a one-page scope with three measurable success criteria.

```bash
cat scope_v1.md                       # a first draft: nothing in it can be measured
python measures.py starters.csv "last quarter"    # the three measures, defined as code, and their baselines
```

**A measure is ready when it has:** a definition someone else can run (here, `measures.py`), a baseline you measured, a target, and a date to check it.
"Faster onboarding" has none of these; "laptop ready on day one: 35% → 80%" has all four.

**Out of scope is part of the scope.** Write down what people will ask for that you're not doing (the chatbot), and when you'd revisit it.

**Constraints and assumptions:** constraints you must work within (contract first, personal data stays inside, CSV only); assumptions you'll test in the pilot (contracts are signed early enough; managers answer in time).

`example_scope.md` is one worked answer (about 300 words: one page). `template_scope.md` is a blank to start from. All people and numbers are fictional.
