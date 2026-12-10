# P4-V1 · How Web APIs Work

Stage 4 · APIs and Integration · lesson 40 of 88

*Work a help desk's API by hand: read its documentation, then create, update and close a ticket, first with curl and then in Python. The first request fails with a 422, because of one missing header.*

**Book:** *Automation Engineering*, chapter P4-V1. The chapter explains the lesson and links to its video.

## Goal

Read an API's documentation, send requests with the right method, URL, headers and body, read status codes to decide whose mistake an error is, and do the same from Python.

## Before you start

- **Builds on:** P1-V9 (HTTP requests and responses), P2-V2 (Python, JSON and APIs).
- **Time:** about 3 hours.
- **Needs:** , with the lab's help desk service running.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `get-token.sh`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Use curl and Python to create, read, update and close tickets in the lab's mock ticketing API.**

Work the help desk API by hand. Read its documentation, then create, read, update and close a ticket with `curl`. Cause four different errors on purpose, and write down whose mistake each one is.

Then do it all again in Python, and make the script stop on the first error.

## Lab walkthrough

Start the lab's help desk and get a token with the lesson's `get-token.sh`. How the token is issued is the subject of the next lesson. Fetch the OpenAPI description and list the operations before sending anything else.

Compare your results with the lesson's `runs.log`. Your ticket ids will differ if your help desk already has tickets in it; the status codes and the shape of each response should match. If your first `POST` returns 422, check for the `Content-Type` header before you check the JSON.

For the four errors, a good record has three columns: the request you sent, the status code and message you got back, and whose mistake it was (yours or the server's), with what you'd do next: fix the request, or retry later.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
