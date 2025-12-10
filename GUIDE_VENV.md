# Hướng Dẫn Sử Dụng Môi Trường Ảo Python (Virtual Environment)

Môi trường ảo (Virtual Environment - `venv`) là công cụ giúp bạn tạo ra một không gian độc lập cho từng dự án. Điều này giúp các thư viện (libraries) của dự án này không bị xung đột với dự án khác.

## 1. Tại sao cần dùng venv?
- **Tránh xung đột:** Dự án A cần `pandas` phiên bản 1.0, dự án B cần `pandas` phiên bản 2.0. Nếu cài chung vào máy sẽ bị lỗi.
- **Dễ quản lý:** Biết chính xác dự án cần những thư viện gì để tạo file `requirements.txt`.
- **Sạch sẽ:** Không làm "rác" hệ điều hành chính của bạn.

## 2. Cách tạo môi trường ảo

Mở Terminal (VS Code hoặc CMD/PowerShell) tại thư mục dự án của bạn và chạy:

```bash
# Cú pháp: python -m venv <tên_môi_trường>
# Thường đặt tên là .venv hoặc venv

python -m venv .venv
```

Lệnh này sẽ tạo ra một thư mục tên là `.venv` chứa bản sao của Python và pip.

## 3. Cách kích hoạt (Activate)

Đây là bước bạn vướng mắc lúc nãy. Bạn cần chạy file script kích hoạt nằm sâu trong thư mục đó.

### Trên Windows (PowerShell):
```powershell
.\.venv\Scripts\Activate.ps1
```
*Mẹo: Gõ `.\.venv\Sc` rồi ấn phím `Tab` để nó tự điền nốt.*

### Trên Windows (CMD - Command Prompt):
```cmd
.venv\Scripts\activate.bat
```

### Trên macOS / Linux:
```bash
source .venv/bin/activate
```

Sau khi kích hoạt thành công, bạn sẽ thấy `(.venv)` hiện ở đầu dòng lệnh.

## 4. Cài đặt thư viện

Khi đã có `(.venv)` ở đầu dòng, mọi lệnh `pip install` sẽ chỉ cài vào môi trường này.

```bash
# Cài thư viện mới
pip install pandas flask

# Lưu danh sách thư viện đã cài vào file để người khác dùng
pip freeze > requirements.txt

# Cài lại toàn bộ từ file requirements.txt
pip install -r requirements.txt
```

## 5. Thoát môi trường ảo

Khi làm xong, muốn quay về Python gốc của máy:

```bash
deactivate
```
