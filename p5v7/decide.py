"""Code or low-code? Apply the team's rules to each request, and say why."""
import yaml
for r in yaml.safe_load(open("requests.yaml")):
    code, low = [], []
    if r["risk"] == "high": code.append("high risk: needs tests, review and an audit trail")
    if r["logic"] == "complex": code.append("complex logic: easier to read, test and change as code")
    if r["volume_per_day"] > 10000: code.append(f"{r['volume_per_day']:,} records a day: batching and performance")
    if "developers" in r["who_maintains"] or r["who_maintains"] in ("marketing",): low.append(f"maintained by {r['who_maintains']}")
    if r["changes"] == "often" and r["logic"] == "simple": low.append("simple and changes often: quick to edit in a workflow")
    if r["risk"] == "low" and r["logic"] == "simple": low.append("low risk, simple")
    choice = "code" if code else "low-code" if low else "either"
    print(f"{r['name']:<40} {choice:<9} {'; '.join(code or low)}")
