import http.server
import socketserver
import os
import sys

PORT = 8000
DIRECTORY = "."

# Handler that suppresses BrokenPipe errors
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def log_message(self, format, *args):
        # Filter favicon logs
        if "favicon.ico" in args[0]:
            return
        sys.stderr.write("%s - - [%s] %s\n" %
                         (self.client_address[0],
                          self.log_date_time_string(),
                          format%args))

    def handle(self):
        try:
            super().handle()
        except (BrokenPipeError, ConnectionResetError):
            pass

class ThreadingSimpleServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    # Allow address reuse to avoid "Address already in use" errors on restart
    allow_reuse_address = True

def run():
    server_address = ('0.0.0.0', PORT)
    httpd = None
    try:
        httpd = ThreadingSimpleServer(server_address, QuietHandler)
        print(f"🚀 高速多线程服务器已重启 (防报错版)!")
        print(f"🌍 手机访问地址: http://192.168.0.236:{PORT}")
        print(f"💻 电脑访问地址: http://localhost:{PORT}")
        print("------------------------------------------------")
        httpd.serve_forever()
    except OSError as e:
        if e.errno == 48:
            print(f"❌ 端口 {PORT} 被占用。请先关闭旧的服务器 (Ctrl+C) 或等待几秒。")
        else:
            raise
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        if httpd:
            httpd.server_close()

if __name__ == '__main__':
    run()
