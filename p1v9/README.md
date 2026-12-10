# P1-V9 · Applications and Databases

Stage 1 · Systems Foundations · lesson 9 of 88

*Click a button on a website and a request travels through three systems. Follow it from the browser to the application to the database, and find it in each one's logs.*

**Book:** *Automation Engineering*, chapter P1-V9. The chapter explains the lesson and links to its video.

## Goal

Describe the three tiers of a web application, read HTTP requests, responses and status codes, explain reverse proxies, APIs and databases, and list what an application depends on.

## Before you start

- **Builds on:** P1-V6 (ports, DNS), P1-V7 (troubleshooting).
- **Time:** about 1.5 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Follow a request from client to application and database.**

Use `curl` to request a page from nginx, then find that exact request in nginx's access log. Install SQLite, create a small `orders` table, insert two rows, and query them with SQL.

Draw the path from browser to web server, application and database, and list each tier's log. Then note one dependency for each tier and what would happen if it failed.

## Lab walkthrough

Ubuntu's nginx writes to `/var/log/nginx/access.log`; reading it needs `sudo`. `curl -I` sends a HEAD request, so the log line shows `"HEAD / HTTP/1.1" 200 0`; a plain `curl` shows `GET` and a byte count. `sudo tail -n 3 /var/log/nginx/access.log` right after the request finds it.

For SQLite, `sudo apt install sqlite3`, then `sqlite3 shop.db` and three statements: `CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total REAL);`, two `INSERT` statements, and `SELECT * FROM orders WHERE customer_id = 42;`. The SQLite part stands alone: it shows SQL without setting up a database server.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
