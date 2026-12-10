# P4-V1 · How Web APIs Work

**Stage 4: APIs and Integration** · Lesson 40 of 88

> Work a help desk's API by hand: read its documentation, then create, update and close a ticket, first with curl and then in Python. The first request fails with a 422, because of one missing header.

## Goal

Read an API's documentation, send requests with the right method, URL, headers and body, read status codes to decide whose mistake an error is, and do the same from Python.

## Before you start

- **Builds on:** P1-V9 (HTTP requests and responses), P2-V2 (Python, JSON and APIs)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Use curl and Python to create, read, update and close tickets in the lab's mock ticketing API.**

Work the help desk API by hand. Read its documentation, then create, read, update and close a ticket with `curl`. Cause four different errors on purpose, and write down whose mistake each one is.

Then do it all again in Python, and make the script stop on the first error.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `get-token.sh`, `lab-services/`, `README.md`, `tickets.py`, `WORKSHEET.md`.

## Lab walkthrough

Start the lab's help desk and get a token with the lesson's `get-token.sh`. How the token is issued is the subject of the next lesson. Fetch the OpenAPI description and list the operations before sending anything else.

Compare your results with the outputs shown in the video. Your ticket ids will differ if your help desk already has tickets in it; the status codes and the shape of each response should match. If your first `POST` returns 422, check for the `Content-Type` header before you check the JSON.

For the four errors, a good record has three columns: the request you sent, the status code and message you got back, and whose mistake it was (yours or the server's), with what you'd do next: fix the request, or retry later.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P3-V8](../p3v8/) · [All lessons](../README.md) · [P4-V2 →](../p4v2/)
