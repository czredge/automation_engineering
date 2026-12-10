# Worksheet: untangle it

1. Run `tangle.py`. Draw the seven links as boxes and arrows. Circle every link whose owner has left or is unknown.
2. Redraw it as a hub: each system connects once, to an integration hub with a queue. How many links and credentials now?
3. Run `direct.py` with chat failing. Which events were lost, and would anyone have noticed?
4. Run the queue version with the same failure. Which events were retried, which went to the dead-letter state, and why is that one different?
5. Look at the order of messages in #it-ops. What changed, and when would that matter?
6. Write the trade-offs in a short table: direct vs hub-and-queue, for speed, failure, ordering, cost and who has to run it.
