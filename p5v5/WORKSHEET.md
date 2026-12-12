# Worksheet: kill the worker

1. Queue five tickets and run `worker_v1.py`. Kill it with `kill -9` after about four seconds. How many messages reached chat, and how many are left in the queue? Where did the rest go?
2. Queue five more and do the same with `worker.py`. What's left in the queue now, and why?
3. Start `worker.py` again. Which message says "redelivered"? Did it post twice to chat? Why not?
4. Make chat return 400 once (lab faults endpoint) and create a ticket. Where did the message go? How would someone find and replay it?
5. Stop the worker, queue two messages, and restart the broker. Are they still there? Which two settings made sure of that?
6. What's the cost of `prefetch_count=1`? When would you raise it?
