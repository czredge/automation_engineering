"""The fallback: a few keyword rules. Worse than the model, but always there, and instant."""
CATEGORY = [("network", ["vpn", "wi-fi", "internet"]),
            ("access", ["password", "access"]),
            ("hardware", ["laptop", "printer", "monitor"]),
            ("software", ["install", "error"])]
def classify(text):
    t = text.lower()
    category = next((c for c, words in CATEGORY if any(w in t for w in words)), "other")
    priority = "urgent" if any(w in t for w in ["down", "can't work", "urgent"]) else "normal"
    return {"category": category, "priority": priority, "summary": text[:80]}
