from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header('content-type', 'text/html; charset=utf-8')
        self.end_headers()

        message = """<h1>안녕하세요</h1>
        <ul>
            <li>파이썬</li>
            <li>서버</li>
            <li>입니다</li>
        </ul>
"""     
        self.wfile.write(message.encode('utf-8'))

host = 'localhost'
port = 8000

server = HTTPServer((host, port), MyHandler)

print(f"서버가 시작되었습니다. http://{host}:{port} 로 접속해보세요.")
print("종료하려면 터미널에서 Ctrl+C를 누르세요.")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\n서버를 종료합니다.")
    server.server_close()
