#!/usr/bin/env python3
"""Serves the sketch and catches the frames it POSTs back, for GIF assembly."""
import base64, http.server, json, os, socketserver, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("FRAME_DIR") or os.path.join(ROOT, ".frames")
PORT = int(os.environ.get("PORT", "8777"))
os.makedirs(OUT, exist_ok=True)

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_POST(self):
        if self.path != "/frame":
            self.send_error(404); return
        n = int(self.headers.get("Content-Length", 0))
        p = json.loads(self.rfile.read(n))
        raw = p["data"].split(",", 1)[1]
        with open(os.path.join(OUT, "f%04d.png" % p["i"]), "wb") as f:
            f.write(base64.b64decode(raw))
        print("frame %04d" % p["i"], flush=True)
        self.send_response(204); self.end_headers()

    def log_message(self, *a):
        pass

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), H) as s:
    print("capture server on http://127.0.0.1:%d  frames -> %s" % (PORT, OUT), flush=True)
    s.serve_forever()
