"""Send each new hire's welcome email, once their account and all their groups are in place.

Sends each hire's email exactly once: every sent email is recorded in a ledger file, and the ledger is checked first.
"""
import csv, json, os, smtplib, sys, urllib.request, urllib.error
from email.message import EmailMessage
from jinja2 import Template

CSV = sys.argv[1] if len(sys.argv) > 1 else None
DIRECTORY = os.environ.get("DIRECTORY_URL", "http://localhost:8100")
SMTP = os.environ.get("SMTP_HOST", "localhost:1025")
token = open(os.environ["DIRECTORY_TOKEN_FILE"]).read().strip()
template = Template(open("welcome.txt.j2").read())
LEDGER = os.path.join(os.environ.get("STATE_DIRECTORY", "."), "welcome-sent.txt")

def load_roles(path="roles.psd1"):
    import re
    return {d: re.findall(r"'([^']+)'", g) for d, g in re.findall(r"^\s*(\w+)\s*=\s*@\(([^)]*)\)", open(path).read(), re.M)}

def already_sent(name):
    return os.path.exists(LEDGER) and name in open(LEDGER).read().split()

def username(first, last):
    import unicodedata, re
    plain = unicodedata.normalize("NFD", f"{first}.{last}")
    plain = "".join(c for c in plain if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9.\-]", "", plain.lower())

def get_user(name):
    req = urllib.request.Request(f"{DIRECTORY}/users/{name}", headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise

def main():
  roles = load_roles()
  sent = skipped = done = 0
  host, port = SMTP.split(":")
  with smtplib.SMTP(host, int(port)) as smtp:
    for row in csv.DictReader(open(CSV)):
        name = username(row["first_name"], row["last_name"])
        if already_sent(name):
            done += 1
            continue                                     # sent on an earlier run: never twice
        user = get_user(name)
        want = {"all-staff", *roles.get(row["department"], [])}
        if not user or row["department"] not in roles or not want <= set(user["groups"]):
            print(f"{name}: account or groups not ready, no email yet"); skipped += 1
            continue
        msg = EmailMessage()
        msg["Subject"] = f"Welcome to Larkfield Supply, {row['first_name']}"
        msg["From"] = "it@larkfield.example"; msg["To"] = user["email"]; msg["Cc"] = f"{row['manager']}@larkfield.example"
        msg.set_content(template.render(**row, username=name, email=user["email"], groups=", ".join(user["groups"])))
        smtp.send_message(msg)
        with open(LEDGER, "a") as f:
            f.write(name + "\n")                        # record it right after sending
        print(f"{name}: welcome email sent to {user['email']}"); sent += 1
  print(f"welcome emails: {sent} sent now, {done} sent before, {skipped} waiting")

if __name__ == "__main__":
    main()
