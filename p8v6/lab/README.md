# Lab: measuring and communicating value

Turn the pilot's data and run logs into a value report a leader can act on, with honest caveats.

```bash
python value_v1.py      # a first draft: the wrong baseline, and a made-up multiplier
python value.py         # like for like: Warehouse before vs during, other teams as a comparison, plus logs and adoption
```

**The data** (fictional): `starters.csv` (last quarter, all teams), `pilot_period.csv` (the 4 pilot weeks, all teams), `pilot_run.log` (the nightly runs), `pilot_adoption.csv` (did managers answer).

**What makes the numbers honest**
- **Like for like:** the pilot was Warehouse only, so compare with Warehouse before, not with everyone.
- **A comparison group:** other teams in the same weeks show whether something else (more laptops in stock, the season) caused the change.
- **Show your assumptions:** minutes per ticket weren't timed, so give a range. Count starter time in days, not invented money.
- **Small samples:** 12 starters; say what one more miss would do.
- **Explain the misses:** a late contract, a laptop that had to be ordered.
- **Don't extrapolate a 4-week pilot to a year** with multipliers nobody can explain.

**The report** (`example_value_report.md`): one line with the result and the ask, the measures against the targets, what it was worth, adoption and reliability, caveats, and the decision you need.
