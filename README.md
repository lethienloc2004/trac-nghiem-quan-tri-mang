# HỆ THỐNG THI TRẮC NGHIỆM TRÊN MÁY TÍNH - HỌC PHẦN: QUẢN TRỊ MẠNG

Hệ thống thi trắc nghiệm trực quan, hiện đại được xây dựng chuẩn theo ngân hàng đề cương ôn tập trắc nghiệm gồm **176 câu hỏi** có đáp án chuẩn và đầy đủ hình ảnh/sơ đồ gốc từ tài liệu.

---

## 🌟 Các Tính Năng Nổi Bật

1. **Phân chia đề thi chuẩn 60 câu/đề & đảo đáp án tự động:**
   - **Đề số 01 (Câu 1 – 60):** Đại cương Mạng máy tính, Mô hình TCP/IP & OSI, Wireshark, NS-3, Subnetting, Giao thức, Port và Thiết bị mạng cơ bản.
   - **Đề số 02 (Câu 61 – 120):** Cáp mạng, Bộ nhớ Cisco (RAM, NVRAM, Flash), Lệnh CLI IOS, Định tuyến tĩnh, RIP, EIGRP, OSPF, Chỉ số AD và Metric.
   - **Đề số 03 (Câu 117 – 176):** Mô phỏng Router ĐH Thành Đô, Chẩn đoán lỗi mạng, Frame Relay, Chuyển mạch Switch và cấu hình VLAN (đủ 60 câu).
   - **Đề số 04 (Câu 121 – 176):** Chuyên đề Thực tế & VLAN cuối (56 câu, không trùng với Đề 01 và Đề 02).
   - **🎲 Đề thi ngẫu nhiên (60 câu):** Tự động bốc ngẫu nhiên 60 câu hỏi từ toàn bộ ngân hàng 176 câu, đảo thứ tự câu hỏi và đảo ngẫu nhiên phương án A, B, C, D chuẩn thi thật.
   - **📖 Toàn bộ ngân hàng (176 câu):** Chế độ ôn tập toàn diện có kèm giải thích chi tiết.
   - **Đảo đáp án tự động:** Ở chế độ **Thi Thật** hoặc **Đề Ngẫu Nhiên**, hệ thống luôn tự động đảo thứ tự các phương án trả lời.

2. **Bảo toàn 100% hình ảnh & sơ đồ từ file gốc:**
   - Hình ảnh kết quả câu lệnh `ping thanhdo.edu.vn` (Câu 37, 38).
   - Bảng kết quả `tracert 10.16.176.23` xác định Default Gateway (Câu 74).
   - Sơ đồ topo mạng kết nối 2 Router, 2 Switch và các máy tính PC (Câu 89).
   - Sơ đồ địa chỉ IP HostA - RouterA - RouterB - HostB qua cổng Serial (Câu 100).
   - Sơ đồ định tuyến Intranet Server Saigon - Hanoi (Câu 102).
   - Sơ đồ chẩn đoán sự cố mạng router DHTD và host CS1 (Câu 121).
   - Toàn bộ sơ đồ bài toán mô phỏng hệ thống mạng ĐH Thành Đô router TD1 và TD2 (Câu 122 - 127).
   - Sơ đồ dịch vụ chuyển đổi địa chỉ mạng NAT kết nối Internet ISP (Câu 159).

3. **Chức năng phòng thi trên máy tính:**
   - **Đồng hồ đếm ngược linh hoạt:** Người dùng tự chọn nhanh (`30`, `45`, `60`, `90` phút, `∞ Tự do`) hoặc nhập số phút bất kỳ (`1–300`); cảnh báo vàng khi còn dưới 5 phút, nhấp nháy đỏ khi dưới 1 phút.
   - **Bảng điều hướng câu hỏi (Question Palette Grid):** Nhảy nhanh đến bất kỳ câu hỏi nào trong 60 câu; hiển thị trạng thái chưa làm, đã chọn, cắm cờ xem lại.
   - **Hỗ trợ phím tắt & phóng to sơ đồ:** Phím `A–F` / `1–6` chọn đáp án, `←/→` chuyển câu, `F` cắm cờ; nhấn vào sơ đồ để phóng to.
   - **Lịch sử thi gần đây:** Tự động lưu 5 lần thi gần nhất trên trình duyệt (`localStorage`).
   - **Hỗ trợ câu hỏi nhiều đáp án:** Checkbox cho các câu chọn 2, chọn 3 đáp án (Câu 122, Câu 128).
   - **Chế độ Ôn Luyện vs Thi Thật:** Cho phép xem đáp án và giải thích ngay lập tức sau khi bấm chọn.
   - **Chấm điểm & Thống kê:** Quy đổi ra thang điểm 10, phân loại kết quả (Xuất sắc, Giỏi, Khá, Trung bình, Chưa đạt).
   - **In ấn & Xuất PDF:** Hỗ trợ lệnh in hoặc lưu PDF chuẩn A4.

---

## 🚀 Hướng Dẫn Sử Dụng

### Cách 1: Mở trực tiếp bằng trình duyệt
Nhấp đúp chuột vào file `index.html` trong thư mục:
`C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang\index.html`

### Cách 2: Chạy qua Web Server cục bộ
Mở PowerShell tại thư mục dự án và chạy:
```powershell
python -m http.server 8080
```
Sau đó truy cập: [http://localhost:8080](http://localhost:8080)

### Cách 3: Đưa lên GitHub Pages (Chạy Online miễn phí)
Dự án đã có sẵn `.nojekyll` và `.gitignore`, toàn bộ đường dẫn ảnh/CSS/JS đều là đường dẫn tương đối nên chạy trực tiếp trên GitHub Pages không cần backend:

1. Tạo một repository mới trên GitHub (ví dụ: `trac-nghiem-quan-tri-mang`, để **Public** nếu dùng tài khoản GitHub Free).
2. Tải / đẩy toàn bộ nội dung trong thư mục dự án (gồm `index.html`, `style.css`, `app.js`, `questions.js`, `images/`, `.nojekyll`) lên nhánh `main` của repository (qua **GitHub Web → Upload files**, **GitHub Desktop**, hoặc dòng lệnh `git`):
   ```powershell
   git init
   git add .
   git commit -m "Deploy QTM quiz"
   git branch -M main
   git remote add origin https://github.com/<username>/<ten-repo>.git
   git push -u origin main
   ```
3. Trên GitHub, vào **Settings → Pages → Build and deployment**:
   - **Source:** chọn `Deploy from a branch`
   - **Branch:** chọn `main` và thư mục `/ (root)` → nhấn **Save**
4. Đợi khoảng 1–2 phút rồi truy cập đường dẫn: `https://<username>.github.io/<ten-repo>/`
