"""Prove it: every high/urgent ticket since FIRST has exactly one chat message and a chat link; others have none."""
import sys, re, collections
from larkfield import HelpDesk, Chat
first = int(sys.argv[1])
hd, chat = HelpDesk("report-bot", "tickets:read"), Chat()
msgs = chat.http.get(f"{chat.base}/api/channels/helpdesk-urgent/messages", timeout=10).json()
posted = collections.Counter(int(m) for x in msgs for m in re.findall(r"HD-(\d+):", x["text"]))
ok = True
for t in hd.request("GET", "/tickets", params={"cursor": first - 1, "limit": 100})["items"]:
    want = 1 if t["priority"] in ("high", "urgent") else 0
    good = posted[t["id"]] == want and bool(t["chat_url"]) == bool(want)
    ok &= good
    print(f"{'PASS' if good else 'FAIL'}  HD-{t['id']} [{t['priority']}] messages {posted[t['id']]}, link {'yes' if t['chat_url'] else 'no'}")
print("all good" if ok else "PROBLEMS FOUND"); sys.exit(0 if ok else 1)
