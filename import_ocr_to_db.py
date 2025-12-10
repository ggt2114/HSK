import sqlite3
import json
import os

import sys

db_path = r'd:\HSK\hsk_learning.db'

# Use CLI arg for json file if provided
default_json = r'd:\HSK\hsk1_full_content.json'
json_path = sys.argv[1] if len(sys.argv) > 1 else default_json

def import_data():
    if not os.path.exists(json_path):
        print(f"❌ File {json_path} không tồn tại.")
        return

    print(f"🔌 Kết nối database: {db_path}")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 1. Tạo bảng book_pages
    print("📦 Đang tạo bảng 'book_pages'...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS book_pages (
            page_number INTEGER PRIMARY KEY,
            content TEXT,
            raw_json TEXT
        )
    ''')
    
    # 2. Đọc dữ liệu JSON
    print("📖 Đọc file JSON...")
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # 3. Import
    print(f"📥 Đang import {len(data)} trang vào database...")
    count = 0
    for item in data:
        page_num = item.get('page')
        text_content = item.get('text', '')
        
        # Lưu cả raw json nếu cần
        raw_json_str = json.dumps(item, ensure_ascii=False)
        
        cursor.execute('''
            INSERT OR REPLACE INTO book_pages (page_number, content, raw_json)
            VALUES (?, ?, ?)
        ''', (page_num, text_content, raw_json_str))
        count += 1
        
    conn.commit()
    conn.close()
    print(f"✅ Hoàn tất! Đã lưu {count} trang vào bảng 'book_pages'.")

if __name__ == "__main__":
    import_data()
