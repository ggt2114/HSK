# HSK1 Digitalization Project

## 📖 Giới Thiệu
Dự án này số hóa sách **"HSK1 XANH LÁ 1.pdf"** (dạng ảnh scan) thành dữ liệu văn bản có cấu trúc (JSON & SQLite) và cung cấp API để truy xuất nội dung, phục vụ cho việc xây dựng ứng dụng học tiếng Trung.

## 🛠️ Yêu Cầu Hệ Thống
1. **Python 3.8+**
2. **Tesseract OCR Engine**:
   - Cần cài đặt để nhận dạng văn bản từ ảnh.
   - **Windows**: Chạy `winget install UB-Mannheim.TesseractOCR` hoặc tải từ [UB-Mannheim/tesseract](https://github.com/UB-Mannheim/tesseract/wiki).
   - Đảm bảo file tồn tại tại: `C:\Program Files\Tesseract-OCR\tesseract.exe`.

## ⚙️ Cài Đặt Môi Trường

1. **Tạo môi trường ảo (Khuyên dùng)**:
   Xem hướng dẫn chi tiết tại file [`GUIDE_VENV.md`](./GUIDE_VENV.md).
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Cài đặt thư viện**:
   ```powershell
   pip install -r requirements.txt
   ```
   *(Nếu lỗi, hãy cài thủ công: `pip install flask pdfplumber pytesseract pillow`)*

## 🚀 Quy Trình Xử Lý Dữ Liệu

Dự án thực hiện theo quy trình 3 bước sau:

### Bước 1: OCR (Hình ảnh -> Văn bản)
Chạy script để quét toàn bộ 170 trang sách và chuyển thành text.
```powershell
python process_hsk_ocr.py
python monitor_progress.py  # để theo dõi tiến trình
```
- **Input**: `HSK1 XANH LÁ 1.pdf` (cần đặt trong thư mục gốc)
- **Output**: `hsk1_full_content.json`, `ocr_progress.log`
- *Lưu ý: Quá trình này có thể mất vài phút tùy cấu hình máy.*

### Bước 2: Kiểm tra dữ liệu (Verify)
Sau khi OCR xong, bạn cần kiểm tra xem dữ liệu JSON có hợp lệ không bằng script:
```powershell
python verify_data.py
```
**Script này sẽ thực hiện:**
- Đếm tổng số trang (phải đủ 170 trang).
- Kiểm tra xem có trang nào bị rỗng (mất chữ) không.
- Tính thống kê số lượng ký tự trung bình mỗi trang.
- In thử nội dung text của một trang ngẫu nhiên để bạn xem trước.

### Bước 3: Nhập liệu vào Database (Import)
Dữ liệu trong JSON là file tĩnh, khó tra cứu. Bước này sẽ đưa dữ liệu vào SQLite để API có thể tìm kiếm nhanh.
```powershell
python import_ocr_to_db.py
```
**Kết quả:**
- Script sẽ tạo bảng mới tên là `book_pages` trong file `hsk_learning.db`.
- Tự động chèn 170 dòng tương ứng với 170 trang sách.
- Mỗi dòng chứa: `page_number` (Số trang), `content` (Nội dung chữ), và `raw_json` (Cấu trúc gốc).

## 🌐 Chạy API Server

Khởi động server Flask để cung cấp dữ liệu cho ứng dụng (Frontend/Mobile App).

```powershell
python app_api.py
```
Server sẽ chạy tại: `http://localhost:5000`

### Danh sách API Endpoints

**1. Sách & Nội Dung (Dữ liệu thực từ PDF)**
- `GET /api/book/pages` : Lấy danh sách toàn bộ trang (kèm preview text).
- `GET /api/book/pages/<page_num>` : Lấy nội dung chi tiết của một trang (VD: `/api/book/pages/10`).
- `GET /api/book/search?q=<từ_khóa>` : Tìm kiếm văn bản trong sách (VD: `/api/book/search?q=Hà Nội`).

**2. Học Tập (Dữ liệu mẫu - Sample)**
- `GET /api/vocabulary` : Danh sách từ vựng mẫu.
- `GET /api/lessons` : Danh sách bài học mẫu.
- `GET /api/stats` : Thống kê hệ thống.

**3. Hệ thống**
- `GET /api/health` : Kiểm tra trạng thái server.

## 📂 Cấu Trúc Thư Mục

- `hsk_learning.db`: SQLite database chính chứa toàn bộ dữ liệu.
- `hsk1_full_content.json`: Dữ liệu thô sau khi OCR.
- `tessdata/`: Chứa model ngôn ngữ cho OCR (chi_sim, vie, eng).
- `app_api.py`: Mã nguồn Server API.
- `process_hsk_ocr.py`: Script chạy OCR.
- `import_ocr_to_db.py`: Script nhập dữ liệu vào DB.
- `verify_data.py`: Script kiểm tra dữ liệu.
- `GUIDE_VENV.md`: Hướng dẫn tạo môi trường ảo Python.

## 🔄 Xử Lý File PDF Khác

Để áp dụng cho các file PDF khác (ví dụ `HSK2.pdf`), bạn thực hiện như sau:

1. Copy file PDF mới vào thư mục dự án.
2. Chạy lệnh OCR với tham số là tên file mới và tên file output JSON:
   ```powershell
   python process_hsk_ocr.py "HSK2.pdf" "hsk2.json"
   ```
3. Sau khi xong, import dữ liệu mới vào database:
   ```powershell
   python import_ocr_to_db.py "hsk2.json"
   ```
   *Lưu ý: Dữ liệu mới sẽ được thêm vào (hoặc ghi đè nếu trùng số trang) trong bảng `book_pages`.*

---
*Dự án HSK Digitalization - 2025*
