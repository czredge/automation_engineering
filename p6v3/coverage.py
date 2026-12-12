"""Which changes arrive without saying who they're for? python coverage.py <since>   (anything listed here can't answer 'why?')"""
import sqlite3, sys
c = sqlite3.connect("file:/srv/auto-lab/data/directory.db?mode=ro", uri=True)
q = """SELECT caller, action, count(*), sum(on_behalf_of IS NULL OR on_behalf_of = ''), sum(request_id IS NULL OR request_id = '')
       FROM log WHERE at >= ? AND action NOT IN ('get_user', 'list_users', 'list_groups') AND action NOT LIKE 'DENIED%' GROUP BY caller, action ORDER BY caller"""
print(f"{'caller':<16} {'action':<14} {'calls':>5} {'no for':>7} {'no request':>11}")
for r in c.execute(q, (sys.argv[1],)): print(f"{r[0]:<16} {r[1]:<14} {r[2]:>5} {r[3]:>7} {r[4]:>11}" + ("   <-- missing context" if r[3] or r[4] else ""))
