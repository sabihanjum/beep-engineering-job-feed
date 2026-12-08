"""HTTP API for searching the job feed."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import load, search


JOBS_PATH = Path(__file__).resolve().parents[1] / "data" / "jobs.json"


class JobsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urlparse(self.path)
        if parsed_url.path != "/jobs":
            self.send_error(404, "Not Found")
            return

        params = parse_qs(parsed_url.query)
        jobs = search(
            load(JOBS_PATH),
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
        )
        jobs.sort(key=lambda job: job.get("posted_on", ""), reverse=True)

        response = json.dumps(jobs).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)


def main():
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer((host, port), JobsHandler)
    print(f"Serving job search on http://{host}:{port}/jobs")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
