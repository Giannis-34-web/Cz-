#!/usr/bin/env python3
"""
Giannis · 拾光录 — Local Server for Mobile Access

Usage:
  python3 serve.py          # Start on default port 8765
  python3 serve.py 8080     # Start on custom port
"""
import http.server
import socket
import sys
import os

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Get local IP
hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)
# Try to get the actual network IP (not 127.0.0.1)
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    local_ip = s.getsockname()[0]
    s.close()
except:
    pass

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        sys.stderr.write(f"[拾光录] {args[0]} {args[1]} {args[2]}\n")

    def end_headers(self):
        # Add headers for PWA + shared network access
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

print("""
🌿 ============================================
   Giannis · 拾光录  —  本地服务器已启动
   
   📱 手机访问（同一 WiFi）：
      http://{local_ip}:{PORT}
   
   💻 本机访问：
      http://localhost:{PORT}
   
   ⚡ 建议：用 Safari/Chrome 打开后
      点击「分享」→「添加到主屏幕」
      即可像 App 一样使用
   
   🛑 按 Ctrl+C 停止服务器
🌿 ============================================
""".format(local_ip=local_ip, PORT=PORT))

httpd = http.server.HTTPServer(("0.0.0.0", PORT), Handler)
try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\n👋 服务器已停止，下次见～")
    httpd.server_close()
