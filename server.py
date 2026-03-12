#!/usr/bin/env python3
"""
Simple HTTP server for Network Tools
Serves static files on local network only
"""
import http.server
import socketserver
import os

PORT = 8888
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class LocalOnlyHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP handler with custom routing for subdirectories"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        """Handle GET requests with custom routing"""
        # Serve home.html for root path
        if self.path == '/':
            self.path = '/home.html'
        # Serve index.html for directory paths
        elif self.path.endswith('/'):
            self.path = self.path + 'index.html'

        return super().do_GET()

    def log_message(self, format, *args):
        """Log requests to console"""
        print(f"[{self.address_string()}] {format % args}")

def main():
    """Start the HTTP server"""
    # Bind to all interfaces so it's accessible on local network
    Handler = LocalOnlyHandler

    with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
        hostname = os.uname().nodename
        print(f"\n{'='*70}")
        print(f"Network Tools Server Running")
        print(f"{'='*70}")
        print(f"\nAccess from this machine:")
        print(f"  Home:          http://localhost:{PORT}/")
        print(f"  JSON Parser:   http://localhost:{PORT}/json-parser/")
        print(f"  FortiGate:     http://localhost:{PORT}/fortigate/")
        print(f"\nAccess from other devices on your network:")
        print(f"  Home:          http://192.168.1.27:{PORT}/")
        print(f"  JSON Parser:   http://192.168.1.27:{PORT}/json-parser/")
        print(f"  FortiGate:     http://192.168.1.27:{PORT}/fortigate/")
        print(f"\nPress Ctrl+C to stop the server")
        print(f"{'='*70}\n")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\nShutting down server...")
            httpd.shutdown()

if __name__ == "__main__":
    main()
