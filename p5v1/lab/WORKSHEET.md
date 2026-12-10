# Worksheet: rebuild it as a workflow

1. Run n8n and build the five nodes: webhook, signature check, IF, post to chat, link back. Which parts of the stage 4 Python code did each node replace?
2. Use the first signature check. Why do real webhooks fail it? (Compare `json.dumps` in Python with `JSON.stringify` in JavaScript.)
3. Fix it with the raw body. Send a forged request with curl. What status code does the forger get, and where do you see the rejection?
4. Make chat fail twice. Open the execution: how long did it take, and which setting retried?
5. Create a ticket while n8n is stopped. What happens to it? What did the Python version have that this workflow doesn't?
6. List what's now stored where: the workflow, the credentials, the webhook secret. Who can see each one?
