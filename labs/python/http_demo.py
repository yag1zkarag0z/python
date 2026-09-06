"""İnternet gerektirmeyen yerel HTTP → JSON deneyi; sunucu iş sonunda kapanır."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.error import HTTPError
from urllib.request import urlopen


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status = 200 if self.path == "/sessions" else 404
        body = json.dumps({"sessions": [{"topic": "python", "minutes": 20}]}).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


def main():
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            with urlopen(base + "/sessions", timeout=2) as response:
                data = json.load(response)
                print(response.status, data)
                assert data["sessions"][0]["minutes"] == 20
            try:
                urlopen(base + "/missing", timeout=2)
            except HTTPError as error:
                print("Beklenen hata:", error.code)
                assert error.code == 404
                error.close()
        finally:
            server.shutdown()
            thread.join(timeout=2)


if __name__ == "__main__":
    main()
