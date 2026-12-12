# Worksheet: cost, speed and reliability

**Task:** add a timeout and a fallback, so tickets still route when the model is slow or down.

1. Measure your AI step on your test set: calls, input and output tokens, time. What would 1,000 tickets cost at your provider's price (or how long would they take locally)?
2. Add a cache. What must be in the key? Prove a prompt change doesn't serve old answers.
3. Make the model slow. How long does one call really take with your timeout? Check your client's retry setting.
4. Add a rules fallback and a circuit breaker. Make the model slow, then down, then bring it back.
5. Score the fallback on your test set. How much worse is it, and how will people know which tickets it handled?

**Hand in:** your usage numbers, the three triage runs (slow, down, back), and the fallback's score.
