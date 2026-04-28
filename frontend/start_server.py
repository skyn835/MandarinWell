import http.server
import socketserver
import os

# 指定端口号
PORT = 8000
# 指定目录 (当前目录)
DIRECTORY = "."

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # 解决跨域问题 (虽然我们主要用 API 跨域，但这里加上更稳妥)
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

# 允许端口复用 (防止重启报错)
socketserver.TCPServer.allow_reuse_address = True

with socketserver.TCPServer(("0.0.0.0", PORT), MyHTTPRequestHandler) as httpd:
    print(f"🚀 Frontend Server running at http://0.0.0.0:{PORT}")
    print(f"📱 手机访问: http://192.168.1.10:{PORT}")
    print("按 Ctrl+C 停止")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止")
        httpd.server_close()
