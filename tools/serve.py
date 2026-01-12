#!/usr/bin/env python3
"""
Simple HTTP server for local development.
Binds to LAN IP to allow phone access when VPN is active.
"""
import http.server
import socketserver
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
IP = sys.argv[2] if len(sys.argv) > 2 else "0.0.0.0"

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {args[0]}")

Handler = MyHTTPRequestHandler

with socketserver.TCPServer((IP, PORT), Handler) as httpd:
    print(f"Serving at http://{IP}:{PORT}")
    print(f"手机访问: http://192.168.0.236:{PORT}/index.html")
    httpd.serve_forever()
