# Tool API

Dự án Django cung cấp API cho các tool độc lập. Hiện tại đã tích hợp tool cào lịch kinh tế từ Investing.com.

## Yêu cầu hệ thống
- Python 3.10+
- pip

## Cài đặt
1. Tạo và kích hoạt virtualenv (tuỳ chọn):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Cài dependencies:
   ```bash
   pip install -r requirements/development.txt
   ```
3. Tạo file cấu hình môi trường:
   ```bash
   copy .env.example .env
   ```

## Chạy server
```bash
python manage.py migrate
python manage.py runserver 0.0.0.0:20001
```
Trang tài liệu API: [http://127.0.0.1:20001/api/tools/docs](http://127.0.0.1:20001/api/tools/docs)

## Tool CLI
Có thể chạy tool cào lịch trực tiếp:
```bash
python calendar_tool.py --date-from 2025-09-22 --date-to 2025-09-25
```

## Deploy tự động
Sử dụng `scripts\\run_server.bat` để chạy server trên toàn mạng nội bộ ở port 20001 (có thể đặt vào thư mục Startup của Windows).


