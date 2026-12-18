from http.server import BaseHTTPRequestHandler, HTTPServer

HTML_FORM = """
<!DOCTYPE html>
<html>
<head><title>Test Login</title></head>
<body>
    <h2>Local HTTP Login Test</h2>
    <form method="POST" action="/login">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
</body>
</html>
"""

class SimpleLoginHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(HTML_FORM.encode("utf-8"))

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode("utf-8")
        
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h3>Login request received! Check Wireshark.</h3>")

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8080), SimpleLoginHandler)
    print("Server running on http://127.0.0.1:8080")
    server.serve_forever()
