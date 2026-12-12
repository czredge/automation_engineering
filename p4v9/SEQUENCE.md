# Sequence: a high-priority ticket reaches chat

```mermaid
sequenceDiagram
    participant HD as Help desk
    participant R as Bridge receiver
    participant Q as Queue (bridge.db)
    participant W as Bridge worker
    participant C as Chat
    HD->>R: POST /hooks/tickets (X-Timestamp, X-Signature)
    R->>R: check signature, age, not seen before
    R->>Q: insert job (ticket id is the key: never twice)
    R-->>HD: 202 Accepted
    W->>Q: next ready job
    W->>C: POST message, Idempotency-Key ticket-<id>-created
    C-->>W: 201 + message URL (or 5xx: retry with backoff)
    W->>Q: save chat URL
    W->>HD: PATCH /tickets/<id> {chat_url}
    W->>Q: done
    Note over W,HD: every 15 min: reconcile from a checkpoint, for webhooks that never arrived
```
