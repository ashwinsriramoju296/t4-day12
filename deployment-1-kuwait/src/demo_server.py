"""Tiny demo HTTP endpoint for the Kuwait deployment (stdlib only)."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.dirname(__file__))
from score import load_rows, summarise


def build_summary(path=None):
    rows = load_rows(path)
    summary = summarise(rows)
    summary["sample_rows"] = [
        {"appointment_id": r["appointment_id"], "lead_days": r["lead_days"], "age": r["age"]}
        for r in rows[:3]
    ]
    return summary


class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = {"status": "ok", "deployment": "kuwait-clinic-noshow"}
        elif self.path == "/summary":
            body = build_summary()
        else:
            self.send_response(404)
            self.end_headers()
            return
        data = json.dumps(body).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        return


def run(port):
    httpd = HTTPServer(("0.0.0.0", port), DemoHandler)
    print("serving on", port)
    httpd.serve_forever()


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8021)
    args = p.parse_args()
    run(args.port)
