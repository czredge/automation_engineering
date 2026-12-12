# Worksheet: change management and rollback

**Task:** ship a workflow change through review and testing, then roll it back cleanly.

1. Put the workflow in Git as it runs today. Check for drift: does the running copy match?
2. Make the change on a branch. Review the diff of the source.
3. Deploy to a staging copy that can't touch real data. Write tests that prove the change, and one that would catch the old behaviour.
4. Write a change record: what, why, risk, test evidence, rollback steps, what to watch after.
5. Deploy to production. Run the tests and your end-to-end check there.
6. Roll back and time it. Show the old behaviour is back. Find out what happens to runs already in flight.
7. Roll forward again, and add what you learned to the change record.

**Hand in:** the Git log, the change record, test output before and after the rollback, and the rollback time.
