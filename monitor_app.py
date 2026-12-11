import BaseHTTPRequestHandler, HTTPServer
import random


class MonitorHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status": "ok"}')
        elif self.path == "/metrics":
            latency_ms = round(random.uniform(40.0, 350.0), 2)
            errors = random.choices([0, 1, 3], weights=[0.75, 0.2, 0.05])[0]
            requests_per_min = random.randint(10, 60)

            body = (
                f"biz_requests_per_min {requests_per_min}\n"
                f"biz_errors_total {errors}\n"
                f"biz_latency_ms {latency_ms}\n"
            )
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), MonitorHandler)
    print("Running on http://localhost:8000/metrics")
    server.serve_forever()