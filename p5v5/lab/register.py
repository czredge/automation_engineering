"""Register this receiver with the help desk, with a shared secret for signatures."""
import secrets, sys, pathlib
from larkfield import HelpDesk
url = sys.argv[1]
p = pathlib.Path("webhook-secret")
if not p.exists():
    p.write_text(secrets.token_hex(32)); p.chmod(0o600)
print(HelpDesk().request("POST", "/webhooks", json={"url": url, "secret": p.read_text()}) | {"secret": "(hidden)"})
