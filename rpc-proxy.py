#!/usr/bin/env python3
"""Local translating proxy for the gno toolchain.

The gno binaries (gnokey) do not honour this VM's egress proxy, and
direct internet egress is blocked, so gnokey cannot reach the Onyx
testnet RPC on its own. This proxy listens on localhost as plain HTTP
(what gnokey is pointed at with -remote http://127.0.0.1:26657) and
re-issues each request as HTTPS to the Onyx RPC through the VM's egress
proxy (urllib honours the proxy env vars and SSL_CERT_FILE).

Localhost only. Fixed upstream: https://rpc.onyx.testnets.gno.land:443

v2: retries transient upstream failures (connection resets, timeouts)
and always answers the client instead of dropping the connection, so
gnokey gets a JSON-RPC error it can report rather than an EOF.
"""
import json
import os
import time
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM = "https://rpc.onyx.testnets.gno.land:443"
LISTEN_HOST = "127.0.0.1"
LISTEN_PORT = 26657
MAX_ATTEMPTS = 4
RETRY_DELAY_S = 2.0


class Handler(BaseHTTPRequestHandler):
    def _forward(self):
        body = None
        length = int(self.headers.get("Content-Length") or 0)
        if length:
            body = self.rfile.read(length)
        url = UPSTREAM + self.path
        ctype = self.headers.get("Content-Type")
        # Broadcasts must be sent exactly once: a retry of the same signed
        # tx lands as a duplicate and the node answers "Tx already exists
        # in cache", which gnokey reports as an error even though the first
        # copy committed. Reads are safe to retry.
        attempts = MAX_ATTEMPTS
        try:
            method = json.loads(body or b"{}").get("method", "")
            if method.startswith("broadcast_tx"):
                attempts = 1
        except Exception:
            pass
        last_err = None
        for attempt in range(1, attempts + 1):
            req = urllib.request.Request(url, data=body, method=self.command)
            if ctype:
                req.add_header("Content-Type", ctype)
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    data = resp.read()
                    status = resp.status
                    rtype = resp.headers.get(
                        "Content-Type", "application/json"
                    )
                self._answer(status, rtype, data)
                return
            except urllib.error.HTTPError as e:
                # Upstream answered with an error status: forward it as-is.
                self._answer(
                    e.code,
                    e.headers.get("Content-Type", "application/json"),
                    e.read(),
                )
                return
            except Exception as e:  # URLError, timeout, reset, ...
                last_err = e
                if attempt < MAX_ATTEMPTS:
                    time.sleep(RETRY_DELAY_S * attempt)
        # All attempts failed: answer 502 so the client sees an error, not EOF.
        payload = json.dumps(
            {
                "jsonrpc": "2.0",
                "id": None,
                "error": {
                    "code": -32000,
                    "message": "proxy: upstream unreachable after retries: %s"
                    % last_err,
                },
            }
        ).encode()
        self._answer(502, "application/json", payload)

    def _answer(self, status, rtype, data):
        try:
            self.send_response(status)
            self.send_header("Content-Type", rtype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):
        self._forward()

    def do_POST(self):
        self._forward()

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    print(
        f"rpc-proxy listening on {LISTEN_HOST}:{LISTEN_PORT} -> {UPSTREAM}",
        flush=True,
    )
    ThreadingHTTPServer((LISTEN_HOST, LISTEN_PORT), Handler).serve_forever()
