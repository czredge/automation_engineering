# Worksheet: accounts from a CSV

1. Run `New-LabUsers.first-try.ps1`. Which rows failed, and why? What's missing from the failed rows in the report?
2. Run the fixed script on a fresh directory. Check every new account's groups with `Invoke-RestMethod` and `Where-Object`.
3. Add two rows to the CSV with names that need cleaning (accents, apostrophes, spaces). What usernames do you get?
4. Run the script a second time. What does the report say, and is that what you'd want? (The next lessons make it safe to rerun.)
5. Use `Get-Member` on the result objects, then write one line that lists only the failures, with their errors.
