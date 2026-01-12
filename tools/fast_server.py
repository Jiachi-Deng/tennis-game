import http.server
import socketserver
import os

PORT = 8000
DIRECTORY = "."

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

class ThreadingSimpleServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True

def run():
    server_address = ('0.0.0.0', PORT)
    httpd = ThreadingSimpleServer(server_address, Handler)
    
    print(f"🚀 高速多线程服务器已启动!")
    print(f"🌍 手机访问地址: http://192.168.0.236:{PORT}")
    print(f"💻 电脑访问地址: http://localhost:{PORT}")
    print("------------------------------------------------")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        httpd.server_close()

if __name__ == '__main__':
    run()
