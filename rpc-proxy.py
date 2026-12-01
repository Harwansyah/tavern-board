#!/usr/bin/env python3
"""Local translating proxy for the gno toolchain.

The gno binaries (gnokey) do not honour this VM's egress proxy, and
direct internet egress is blocked, so gnokey cannot reach the Onyx
testnet RPC on its own. This proxy listens on localhost as plain HTTP
(what gnokey is pointed at with -remote http://127.0.0.1:26657) and
re-issues each request as HTTPS to the Onyx RPC through the VM's egress
proxy (urllib honours the proxy env vars and SSL_CERT_FILE).

Localhost only. Fixed upstream: https://rpc.onyx.testnets.gno.land:443
"""
import json
import os
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM = "https://rpc.onyx.testnets.gno.land:443"
LISTEN_HOST = "127.0.0.1"
LISTEN_PORT = 26657


class Handler(BaseHTTPRequestHandler):
    def _forward(self):
        body = None
        length = int(self.headers.get("Content-Length") or 0)
        if length:
            body = self.rfile.read(length)
        url = UPSTREAM + self.path
        req = urllib.request.Request(url, data=body, method=self.command)
        ctype = self.headers.get("Content-Type")
        if ctype:
            req.add_header("Content-Type", ctype)
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
                status = resp.status
                rtype = resp.headers.get("Content-Type", "application/json")
        except urllib.error.HTTPError as e:
            data = e.read()
            status = e.code
            rtype = e.headers.get("Content-Type", "application/json")
        self.send_response(status)
        self.send_header("Content-Type", rtype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._forward()

    def do_POST(self):
        self._forward()

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    print(f"rpc-proxy listening on {LISTEN_HOST}:{LISTEN_PORT} -> {UPSTREAM}", flush=True)
    ThreadingHTTPServer((LISTEN_HOST, LISTEN_PORT), Handler).serve_forever()
