"""Local server: serves the web app and forwards AI requests, so the API key stays off the page."""
import json, os, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGE = Path(__file__).parent / "standalone.html"
HOSTS = {"localhost:8000", "127.0.0.1:8000"}

class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body, kind="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != "/":
            return self.reply(404, b"{}")
        self.reply(200, PAGE.read_bytes(), "text/html")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        if (self.path != "/api/ai" or self.headers.get("Host") not in HOSTS
                or self.headers.get("Content-Type") != "application/json" or length > 20000):
            return self.reply(403, b"{}")
        try:
            prompt = json.loads(self.rfile.read(length))["prompt"]
            req = urllib.request.Request("https://api.anthropic.com/v1/messages", json.dumps({
                "model": "claude-sonnet-5-6", "max_tokens": 1000,
                "messages": [{"role": "user", "content": prompt}]}).encode(), {
                "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01",
                "content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)
            text = "".join(b.get("text", "") for b in data["content"])
            self.reply(200, json.dumps({"text": text}).encode())
        except Exception as e:
            print("AI request failed:", type(e).__name__, e)
            self.reply(502, b"{}")

if __name__ == "__main__":
    print("http://localhost:8000")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
