#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Khởi động máy chủ Web Localhost cho Hệ Thống Thi Trắc Nghiệm Quản Trị Mạng
Tự động mở trình duyệt tại: http://localhost:8080 hoặc http://localhost
"""
import os
import sys
import webbrowser
import http.server
import socketserver
import time

PROJECT_DIR = r"C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang"
if not os.path.exists(PROJECT_DIR):
    PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(PROJECT_DIR)

PORT = 8080
URL = f"http://localhost:{PORT}"

print("=" * 72)
print("  🎓 HỆ THỐNG THI TRẮC NGHIỆM TRÊN MÁY TÍNH - MÔN QUẢN TRỊ MẠNG")
print(f"  🌐 Máy chủ Web Localhost: {URL}")
print(f"  🌐 Có thể truy cập cả 2 cổng: http://localhost:{PORT}  và  http://localhost")
print("=" * 72)

def is_port_active(port):
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

print(f"\n👉 Đang tự động mở trình duyệt Web của bạn...")
webbrowser.open(URL)

if is_port_active(PORT):
    print(f"\n✓ Máy chủ Web đang chạy sẵn sàng trên cổng {PORT}!")
    print(f"✓ Nếu trình duyệt không tự mở, hãy bấm vào link: {URL}")
    print("\n(Giữ cửa sổ này mở để duy trì máy chủ, hoặc nhấn Ctrl+C để thoát)")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nĐã kết thúc.")
        sys.exit(0)
else:
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=PROJECT_DIR, **kwargs)

    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"✓ Máy chủ bắt đầu phục vụ tại {URL}...")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nĐã dừng máy chủ.")
