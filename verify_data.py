import json
import os
import random

json_file = r'd:\HSK\hsk1_full_content.json'

def verify_data():
    if not os.path.exists(json_file):
        print("❌ File json không tồn tại!")
        return

    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        total_pages = len(data)
        print(f"✅ Tải thành công! Tổng số trang: {total_pages}")
        
        # Check integrity
        empty_pages = [p['page'] for p in data if not p.get('text') or len(p['text'].strip()) == 0]
        if empty_pages:
            print(f"⚠️ Các trang rỗng (không có text): {empty_pages}")
        else:
            print("✅ Không có trang rỗng.")
            
        # Stats
        total_chars = sum(len(p.get('text', '')) for p in data)
        avg_chars = total_chars / total_pages if total_pages > 0 else 0
        print(f"📊 Tổng ký tự: {total_chars}")
        print(f"📊 Trung bình ký tự/trang: {int(avg_chars)}")
        
        # Random sample
        print("\n🔎 --- Kiểm tra ngẫu nhiên 1 trang ---")
        sample = random.choice(data)
        print(f"Trang {sample['page']}:")
        print("-" * 40)
        print(sample.get('text', '')[:500] + "...") # Print first 500 chars
        print("-" * 40)
        
    except json.JSONDecodeError:
        print("❌ Lỗi: File JSON không hợp lệ (format error).")
    except Exception as e:
        print(f"❌ Lỗi không xác định: {e}")

if __name__ == "__main__":
    verify_data()
