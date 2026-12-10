# Handover test: Kim Ito (desk-side on-call), using only this pack

| scenario | what Kim did | worked? | pack change |
|---|---|---|---|
| Chat down during the nightly run | runbook "failed halfway": checked chat, ran it again | yes: E-1046 created once, nothing duplicated | add: "no run line at the end of the log means it stopped early" |
| HR renamed a column | runbook "every row rejected": compared the header with REQUIRED | yes, found "Start Date" in 2 minutes | none |
| "Ola didn't get a ticket" | grep E-1043 prestart.log | yes: rejected, missing start date | none |
| Dry run of the renamed export | --dry-run | the output said "HR has been told", but nothing was sent | fixed in prestart.py |

Accepted by: Kim Ito, Lee Park. Open questions: none.
