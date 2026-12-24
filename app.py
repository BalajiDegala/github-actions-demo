"""A tiny temperature-conversion web app (standard library only)."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 33


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def handle(url):
    """Return (status code, response data) for a request URL."""
    parsed = urlparse(url)
    if parsed.path == "/health":
        return 200, {"status": "ok"}
    if parsed.path == "/convert":
        query = parse_qs(parsed.query)
        try:
            if "c" in query:
                return 200, {"fahrenheit": celsius_to_fahrenheit(float(query["c"][0]))}
            if "f" in query:
                return 200, {"celsius": fahrenheit_to_celsius(float(query["f"][0]))}
        except ValueError:
            return 400, {"error": "temperature must be a number"}
        return 400, {"error": "use /convert?c=100 or /convert?f=212"}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, data = handle(self.path)
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Listening on http://localhost:8000", flush=True)
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
