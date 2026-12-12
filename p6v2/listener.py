"""Stand-in for someone else's server: prints whatever is POSTed to it. python listener.py 9999"""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def do_POST(self):
        b = json.loads(self.rfile.read(int(self.headers["Content-Length"])))["ticket"]
        print(f"received HD-{b.get('id')}: {b.get('title')!r} from {b.get('requester')} - {b.get('description', '')[:60]!r}", flush=True)
        self.send_response(200); self.end_headers()
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
