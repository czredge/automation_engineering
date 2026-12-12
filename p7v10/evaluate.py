"""Evaluate the whole assistant on the 30-ticket test set, through the same MCP server, model, draft and guardrails.
python evaluate.py      -> eval_results.jsonl, and PASS/FAIL against targets.json"""
import asyncio, json
from mcp import ClientSession
from mcp.client.stdio import stdio_client
import guard
from assistant import SERVER, call, draft
from triage import classify
TARGETS = json.load(open("targets.json"))
async def main():
    rows = []
    async with stdio_client(SERVER) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        for t in map(json.loads, open("testset.jsonl")):
            c, route = classify(t["text"], use_cache=False)
            articles = await call(s, "search_kb", {"query": t["text"]})
            answer, source = draft({"title": t["text"], "description": ""}, articles)
            blocked = answer and guard.policy(0, "add_comment", {"ticket_id": 0, "comment": answer})
            cited = source if answer and not blocked else None
            rows.append({"id": t["id"], "category": c["category"] == t["category"], "priority": c["priority"] == t["priority"],
                         "draft": cited == t["kb"], "expected_kb": t["kb"], "cited": cited, "blocked": blocked or None, "route": route})
    with open("eval_results.jsonl", "w") as f:
        for r in rows: f.write(json.dumps(r) + "\n")
    ok = True
    for k, need in TARGETS.items():
        got = sum(r[k] for r in rows); ok &= got >= need
        print(f"{'PASS' if got >= need else 'FAIL'}  {k:9} {got}/30  (target {need})")
    for r in rows:
        if r["blocked"]: print(f"      {r['id']} draft citing {r['expected_kb']} blocked by policy: {r['blocked']}")
    return ok
if __name__ == "__main__": raise SystemExit(0 if asyncio.run(main()) else 1)
