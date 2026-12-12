# Discovery notes: new starters (People team)

## The request
Maya (Head of People): "an AI chatbot that answers new starters' questions". A solution, not a problem. Ask what it should change.

## What people said
- Maya: success = "productive on day one"; trigger was a survey comment, "no laptop for three days". Assumes IT is told "as soon as we know".
- Sam (HR): sends the IT form **only after the contract is signed, batched on Fridays**. Waits for the hiring manager for equipment and access. "Contract back Tuesday, form Friday, started Monday."
- Lee (IT desk-side): form arrives "one or two days before". Accounts: automatic, day before start. **Laptop: 3 working days if in stock, ~8 if ordered.**
- Jo (warehouse): starter waited 3 days for a laptop. Raises access tickets after day one "because nobody asked me before".

## To check with data
- How many days before the start does IT get the form? (Lee: 1-2)
- How often is the laptop ready on day one?
- Is the account a problem? (Lee says no.)
- How many access tickets in the first week?

## Constraints
- HR system: CSV export only, no API.
- New-starter data is personal data: it stays inside the company.
- IT can't be told before the contract is signed (HR policy). Confirm: can the *equipment* questions go to the manager earlier?

## What the data shows (starters.csv, 40 starters last quarter)
- IT hears about a new starter a median **2 working days** before the start; the offer was accepted a median **21** working days before.
- Accounts are fine: ready on day one for 37 of 40.
- **Laptops: ready on day one for 14 of 40.** The other 26 waited 87 working days in total. Even in-stock laptops were late for 16 of 29.
- 128 access tickets in the first week (3.2 per starter): access nobody asked about before the start.

## The real problem
New starters lose days without a laptop, and their managers raise access tickets after the start, because IT hears about them 2 working days before the start, when laptops need 3 to 8. A chatbot wouldn't change either number.
