"""
Optional local server for previewing this site in VS Code.

A static HTML/CSS page like this one doesn't need Python or Java to
"run" — any browser opens it directly. This script just spins up a
tiny local web server, which some browsers/videos prefer over
double-clicking the file directly (double-clicking still works fine
in most cases).

HOW TO RUN:
1. Open a terminal in this folder (the one with index.html) in VS Code.
2. Run:  python serve.py
   (On some systems the command is "python3 serve.py")
3. Open the link it prints, e.g. http://localhost:8000
4. Press Ctrl+C in the terminal to stop the server when you're done.

No installs needed — this only uses Python's built-in libraries.
"""

import http.server
import socketserver
import webbrowser

PORT = 8000

handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), handler) as httpd:
    url = f"http://localhost:{PORT}"
    print(f"Serving this folder at {url}  (press Ctrl+C to stop)")
    webbrowser.open(url)
    httpd.serve_forever()
