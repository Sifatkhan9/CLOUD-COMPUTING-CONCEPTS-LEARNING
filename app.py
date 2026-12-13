"""Cloud Status Microservice for DevOps Assignment 3 (CSC418)."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os


def get_service_info() -> dict:
    """Return core service metadata."""
    return {
        "service": "cloud-status-service",
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "production"),
        "status": "running",
    }


class RequestHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/":
            self._send_json(200, get_service_info())
        else:
            self._send_json(404, {"error": "Not Found"})


def run(port: int = 8080) -> None:
    server = HTTPServer(("0.0.0.0", port), RequestHandler)
    print(f"Cloud Status Service listening on port {port}")
    server.serve_forever()


if __name__ == "__main__":
    run(int(os.getenv("PORT", "8080")))
