# Worksheet: safe to run twice

1. Reset the directory, set the fault (5 writes, then 3 failures) and run `New-LabUsers.ps1`. Which account was left half done? Run it again. Why doesn't it fix it?
2. Run `Sync-LabUsers.ps1`. What does it report for each user? Run it once more: what changed?
3. Set a short fault (`fail_next: 2`). How long did the run take, and why? Which errors does the script retry, and which does it not? Why not retry a 409?
4. Set a long fault (`fail_next: 12`). What's the exit code? Run it again after the fault is used up: does it finish the job?
5. Write two sentences for a runbook: what to do when this script exits with 1.
