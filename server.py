import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class ROSCloudHandler(BaseHTTPRequestHandler):
    def send_json(self, data):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def do_GET(self):
        print(f"[GET] {self.path} | Headers: {dict(self.headers)}")
        response = {
            "status": 0,
            "code": 200,
            "version": "1.201901",
            "latest_version": "1.201901",
            "force_update": False,
            "patch_list": [],
            "servers": [
                {
                    "id": 1,
                    "name": "Fan-Made Test Server (Asia)",
                    "ip": "127.0.0.1",
                    "port": 9999,
                    "status": 1
                }
            ]
        }
        self.send_json(response)

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8', errors='ignore')
        print(f"[POST] {self.path} | Body: {body}")
        self.send_json({"status": 0, "code": 200, "msg": "OK"})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    print(f"ROS Cloud Test Server running on port {port}...")
    HTTPServer(('0.0.0.0', port), ROSCloudHandler).serve_forever()
