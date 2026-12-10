# Runbook: pre-start notice to IT

## Run it by hand
`python prestart.py <export.csv>` (add `--dry-run` to see what it would do). Safe to run any number of times.

## Check it ran
`tail -1 prestart.log` shows the last run: created, already done, not in pilot, rejected.
If the last line isn't a `run` line, the run stopped early: see "failed halfway".
The monitor alerts #it-ops if there's no run line for 26 hours.

## "A new starter didn't get a ticket"
1. `grep <employee_ref> prestart.log`
2. `rejected`: the reason says what HR must fix (it's also posted in #it-ops). Fixed rows are picked up the next night, or run it by hand.
3. Nothing at all: the person isn't in the export yet (contract not signed), or isn't in a pilot department.

## The run failed halfway (an error and a traceback)
Usually chat or the help desk was unavailable. Check they're up, then **run it again**: it remembers which tickets exist and which managers were asked, so nothing is duplicated.

## Every row is rejected with "missing ..."
HR changed the export's columns. Compare `head -1` of the export with the column names in `REQUIRED` in `prestart.py`, and agree the change with HR before editing the code.

## Turn it off
Remove the nightly job. Nothing else depends on it; tickets already created stay.
