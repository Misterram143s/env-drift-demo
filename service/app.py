"""A tiny order service, used to show the check working in a second repository."""

import http.server
import os

PORT = int(os.environ.get("PORT", "8080"))
DATABASE_URL = os.environ["DATABASE_URL"]


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = ("orders are in %s\n" % DATABASE_URL).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    http.server.HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
