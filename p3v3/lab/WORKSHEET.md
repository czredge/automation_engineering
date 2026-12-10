# Worksheet: from one-off to tool

1. Run `check_groups.py`. What does it find, what does it miss, and what's its exit code?
2. Install `groupcheck` and run it for every department. What does it find that the one-off didn't?
3. Run it from a different folder before you create the settings file. What exit code do you get, and why does it matter that it isn't 1?
4. Point the settings at a wrong URL. What does the log say? What exit code?
5. Add a `--fix` option that adds missing groups, but only when `--yes` is also given. Log every change it makes.
