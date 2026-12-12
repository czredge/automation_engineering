# P1-V9 · Applications and Databases

Stage 1 · Systems Foundations · Lesson 9 of 88

*Click a button on a website and a request travels through three systems. Follow it from the browser to the application to the database, and find it in each one's logs.*

**Video:** this lesson's video is linked from chapter P1-V9 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Follow a request from client to web server, and store and query data in a database.

## Before you start

**Builds on:** P1-V6 (ports, DNS), P1-V7 (troubleshooting)

**Before you start:** Lab folder `p1v9`. Time: about 1.5 hours.

## Files

No files: this lab uses your own practice lab.

## Steps

**The web tier**

1. Request a page: `curl http://localhost/ -o /dev/null -w '%{http_code}\n'` prints `200`.
2. Find that request in the access log. Read it as: client address, time, request, status, size, and client program. Your size and version may differ:
```
$ sudo tail -n 1 /var/log/nginx/access.log
127.0.0.1 - - [07/Dec/2026:10:15:02 -0500] "GET / HTTP/1.1" 200 615 "-" "curl/8.5.0"
```

**The data tier**

1. Install SQLite and open a database: `sudo apt install -y sqlite3`, then `sqlite3 ~/shop.db`
2. Create a table, add two orders, and query them:
```
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, item TEXT, total REAL);
INSERT INTO orders (customer_id, item, total) VALUES (42, 'Dog food', 39.90);
INSERT INTO orders (customer_id, item, total) VALUES (7, 'Cat toy', 8.50);
SELECT * FROM orders WHERE customer_id = 42;
.quit
```

**Map it**

1. Draw the path: browser → web server → application → database.
2. Under each tier, write its log and one dependency, and what happens if that dependency fails. For example: web server, `/var/log/nginx/access.log`, depends on port 80; if another program holds the port, nginx won't start.

## You're done when

- [ ] You've found your own request in the access log.
- [ ] Your query returns customer 42's order.
- [ ] Your diagram lists a log and a dependency for each tier.

## If it doesn't work

- **Permission denied on the access log.** Use `sudo`. The log belongs to `www-data` and the `adm` group.
- **The log shows `HEAD` instead of `GET`.** You used `curl -I`, which sends a HEAD request. Drop `-I` to send a GET.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p1v8](../p1v8/) · [All lessons](../README.md) · [p1v10 →](../p1v10/)
