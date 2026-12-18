import ssl
from http.server import BaseHTTPRequestHandler, HTTPServer

HTML_FORM = """
<!DOCTYPE html>
<html>
<head><title>Secure HTTPS Login</title></head>
<body>
    <h2>Local HTTPS Login Test (Encrypted)</h2>
    <form method="POST" action="/login">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
</body>
</html>
"""

class SecureLoginHandler(BaseHTTPRequestHandler):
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
        self.wfile.write(b"<h3>Encrypted login received! Check Wireshark.</h3>")

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8443), SecureLoginHandler)
    
    # Wrap the server socket with SSL/TLS
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
    server.socket = context.wrap_socket(server.socket, server_side=True)
    
    print("Secure server running on https://127.0.0.1:8443")
    server.serve_forever()
