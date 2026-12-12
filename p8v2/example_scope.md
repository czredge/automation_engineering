# Scope: new-starter notice to IT

**Problem** (from discovery): new starters lose days without a laptop, and managers raise access tickets after the start,
because IT hears about them a median of 2 working days before the start, when laptops need 3 to 8.

**Sponsor:** Maya Okafor, Head of People. **Users:** Sam Reyes (HR), hiring managers, IT desk-side (Lee Park).

**In scope**
- When a contract is signed, IT gets a pre-start ticket the same night, with the start date and role (from the HR system's nightly CSV export).
- The hiring manager is asked, in chat, for equipment and access for the role, and answers into that ticket.
- A pilot with the Warehouse team for four weeks, then a go/no-go decision.

**Out of scope**
- A chatbot for new starters (revisit after the pilot, if questions remain a problem).
- Replacing or integrating directly with the HR system (CSV export only).
- Changing how laptops are bought or how many are kept in stock.

**Constraints:** IT is told only after the contract is signed (HR policy). Personal data stays inside the company: no outside services.
The pre-start ticket holds name, role, start date and manager, nothing more.

**Success measures** (defined in `measures.py`; baseline from last quarter, 40 starters)
| measure | baseline | target after the pilot |
|---|---|---|
| 1. laptop ready on day one | 35% | 80% or more |
| 2. IT notice before the start | median 2 working days | median 8 or more |
| 3. access tickets in the first week | 3.2 per starter | 1.0 or fewer |

**Assumptions to check in the pilot:** contracts are signed at least 8 working days before most starts; managers answer within 2 working days.

**Sign-off:** Maya Okafor (sponsor), Lee Park (IT desk-side). Changes to scope go through Maya.
