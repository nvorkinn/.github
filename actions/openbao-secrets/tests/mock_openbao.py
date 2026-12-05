"""A stand-in for GitHub's OIDC token endpoint and the bits of OpenBao that fetch-secrets.sh uses, for its tests.

Usage: python3 mock_openbao.py <port file> <request log>. Listens on a free port of 127.0.0.1, writes the port to the
port file, and appends "<METHOD> <path>" to the request log for every request.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

REQUEST_TOKEN = "request-token"
AUDIENCE = "https://openbao.example.test"
JWT = "header.payload.signature"
ROLE = "test-role"
CLIENT_TOKEN = "s.client-token"

# KV v2 secrets under the mount "secret".
SECRETS = {
    "app/prod/db": {"user": "app", "password": "db-pass word"},
    "app/prod/api": {"key": "api-key-123", "empty": "", "multi": "line one\nline two", "number": 5},
    "shared/smtp": {"password": "smtp-secret"},
}
FORBIDDEN_PREFIX = "other/"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body=None):
        data = b"" if body is None else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def record(self):
        with open(sys.argv[2], "a") as log:
            log.write(f"{self.command} {urlsplit(self.path).path}\n")

    def do_GET(self):
        self.record()
        url = urlsplit(self.path)
        if url.path == "/oidc":
            query = parse_qs(url.query)
            if self.headers.get("Authorization") != f"bearer {REQUEST_TOKEN}":
                return self.reply(401, {"message": "bad request token"})
            if query.get("audience") != [AUDIENCE] or query.get("api-version") != ["2.0"]:
                return self.reply(400, {"message": "bad query"})
            return self.reply(200, {"value": JWT})
        if url.path.startswith("/v1/secret/data/"):
            if self.headers.get("X-Vault-Token") != CLIENT_TOKEN:
                return self.reply(403, {"errors": ["permission denied"]})
            path = url.path[len("/v1/secret/data/") :]
            if path.startswith(FORBIDDEN_PREFIX):
                return self.reply(403, {"errors": ["1 error occurred:\n\t* permission denied\n\n"]})
            if path not in SECRETS:
                return self.reply(404, {"errors": []})
            return self.reply(200, {"data": {"data": SECRETS[path], "metadata": {"version": 1}}})
        return self.reply(404, {"errors": []})

    def do_POST(self):
        self.record()
        url = urlsplit(self.path)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)) or 0)
        if url.path == "/v1/auth/jwt/login":
            request = json.loads(body or b"{}")
            if request.get("role") != ROLE:
                return self.reply(400, {"errors": [f'role "{request.get("role")}" could not be found']})
            if request.get("jwt") != JWT:
                return self.reply(400, {"errors": ["error validating token: invalid audience (aud) claim"]})
            return self.reply(200, {"auth": {"client_token": CLIENT_TOKEN, "lease_duration": 300}})
        if url.path == "/v1/auth/token/revoke-self":
            if self.headers.get("X-Vault-Token") != CLIENT_TOKEN:
                return self.reply(403, {"errors": ["permission denied"]})
            return self.reply(204)
        return self.reply(404, {"errors": []})


server = HTTPServer(("127.0.0.1", 0), Handler)
with open(sys.argv[1], "w") as port_file:
    port_file.write(str(server.server_address[1]))
server.serve_forever()
