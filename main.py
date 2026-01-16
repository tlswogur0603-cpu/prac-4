from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        try:
            with open('index.html', 'rb') as f:
                content = f.read()

            self.send_response(200)
            self.send_header('content-type', 'text/html; charset=utf-8')
            self.end_headers()

            self.wfile.write(content)

        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"File Not Found")

if __name__ == "__main__":
    host = 'localhost'
    port = 8000
    server = HTTPServer((host, port), MyHandler)
    
    print(f"서버가 시작되었습니다. http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n서버를 종료합니다.")
        server.server_close()