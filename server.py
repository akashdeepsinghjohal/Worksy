from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from urllib import parse

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
PORT = 5000

class Handler(BaseHTTPRequestHandler):
    def _set_headers(self, code=200):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers(200)

    def do_POST(self):
        if self.path != '/bookings':
            self._set_headers(404)
            self.wfile.write(json.dumps({'error': 'Not found'}).encode())
            return
        length = int(self.headers.get('Content-Length', 0))
        if length == 0:
            self._set_headers(400)
            self.wfile.write(json.dumps({'error': 'No body'}).encode())
            return
        body = self.rfile.read(length)
        try:
            data = json.loads(body.decode('utf-8'))
        except Exception as e:
            self._set_headers(400)
            self.wfile.write(json.dumps({'error': 'Invalid JSON', 'details': str(e)}).encode())
            return
        os.makedirs(DATA_DIR, exist_ok=True)
        filepath = os.path.join(DATA_DIR, 'bookings.jsonl')
        try:
            with open(filepath, 'a', encoding='utf-8') as f:
                f.write(json.dumps(data, ensure_ascii=False) + '\n')
        except Exception as e:
            self._set_headers(500)
            self.wfile.write(json.dumps({'error': 'Failed to write file', 'details': str(e)}).encode())
            return
        self._set_headers(200)
        self.wfile.write(json.dumps({'status': 'ok'}).encode())

if __name__ == '__main__':
    print(f"Starting server on http://localhost:{PORT} — data will be saved into {DATA_DIR}")
    server = HTTPServer(('0.0.0.0', PORT), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('Stopping server')
        server.server_close()
