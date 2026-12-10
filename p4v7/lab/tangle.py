"""How tangled is it? Links, credentials and single points of knowledge."""
import yaml, collections
links = yaml.safe_load(open("integrations.yaml"))
systems = sorted({l["from"] for l in links} | {l["to"] for l in links})
creds = {(l["from"], l["owner"]) for l in links} | {(l["to"], l["owner"]) for l in links}
owners = collections.Counter(l["owner"] for l in links)
n = len(systems)
print(f"{n} systems, {len(links)} direct links, about {len(creds)} stored credentials")
print(f"if every system talked to every other: {n * (n - 1)} one-way links; through one hub: {2 * n}")
print("owners:", ", ".join(f"{o} ({c})" for o, c in owners.most_common()))
