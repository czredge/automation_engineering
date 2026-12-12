# Worksheet: human-in-the-loop approvals

**Task:** make every write action wait for a human to approve it in the chat channel.

1. Split the assistant's tools into reads and writes. Take every write credential away from the assistant.
2. Collect its proposed writes into one change set, with the evidence a person needs to judge them.
3. Post it to chat with approve and reject links that only the named approvers can use.
4. Execute only on approval, once. Reject, double clicks and forged links do nothing.
5. Expire unanswered change sets: nothing happens, and chat is told.
6. Run three: one you reject, one you approve, one you ignore. Show the ticket after each, and the approvals log.

**Hand in:** the chat messages, the tickets before and after, and the approvals log.
