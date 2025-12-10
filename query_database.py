"""
Công cụ truy vấn database SQLite cho HSK Learning App
"""

import sqlite3
import json
from tabulate import tabulate

db_path = r'd:\HSK\hsk_learning.db'

def get_connection():
    """Kết nối đến database"""
    return sqlite3.connect(db_path)

def get_vocabulary_by_lesson(lesson_id):
    """Lấy tất cả từ vựng của một bài học"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT v.id, v.chinese, v.pinyin, v.vietnamese, v.english, v.category
        FROM vocabulary v
        JOIN lesson_vocabulary lv ON v.id = lv.vocabulary_id
        WHERE lv.lesson_id = ?
        ORDER BY lv.order_index
    ''', (lesson_id,))
    
    columns = ['ID', 'Chinese', 'Pinyin', 'Vietnamese', 'English', 'Category']
    rows = cursor.fetchall()
    conn.close()
    
    return columns, rows

def get_all_lessons():
    """Lấy tất cả bài học"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, title, description, hsk_level
        FROM lessons
        ORDER BY id
    ''')
    
    columns = ['ID', 'Title', 'Description', 'HSK Level']
    rows = cursor.fetchall()
    conn.close()
    
    return columns, rows

def get_vocabulary_by_category(category):
    """Lấy từ vựng theo danh mục"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, chinese, pinyin, vietnamese, english
        FROM vocabulary
        WHERE category = ?
        ORDER BY chinese
    ''', (category,))
    
    columns = ['ID', 'Chinese', 'Pinyin', 'Vietnamese', 'English']
    rows = cursor.fetchall()
    conn.close()
    
    return columns, rows

def export_to_json(output_file):
    """Xuất database thành JSON"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Lấy bài học
    cursor.execute('SELECT * FROM lessons ORDER BY id')
    lessons = []
    for row in cursor.fetchall():
        lessons.append({
            'id': row[0],
            'title': row[1],
            'description': row[2],
            'hsk_level': row[3]
        })
    
    # Lấy từ vựng
    cursor.execute('SELECT * FROM vocabulary ORDER BY id')
    vocabulary = []
    for row in cursor.fetchall():
        vocabulary.append({
            'id': row[0],
            'chinese': row[1],
            'pinyin': row[2],
            'vietnamese': row[3],
            'english': row[4],
            'hsk_level': row[5],
            'category': row[6]
        })
    
    data = {
        'lessons': lessons,
        'vocabulary': vocabulary
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    conn.close()
    print(f"✓ Đã xuất dữ liệu vào: {output_file}")

def export_to_csv(output_file):
    """Xuất từ vựng thành CSV"""
    import csv
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT chinese, pinyin, vietnamese, english, hsk_level, category
        FROM vocabulary
        ORDER BY id
    ''')
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Chinese', 'Pinyin', 'Vietnamese', 'English', 'HSK Level', 'Category'])
        writer.writerows(cursor.fetchall())
    
    conn.close()
    print(f"✓ Đã xuất dữ liệu vào: {output_file}")

def print_database_info():
    """In thông tin database"""
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\n" + "=" * 80)
    print("THÔNG TIN DATABASE")
    print("=" * 80)
    
    # Bài học
    print("\n📚 DANH SÁCH BÀI HỌC:")
    print("-" * 80)
    columns, rows = get_all_lessons()
    print(tabulate(rows, headers=columns, tablefmt="grid"))
    
    # Từ vựng theo danh mục
    print("\n📝 DANH MỤC TỪ VỰNG:")
    print("-" * 80)
    cursor.execute('SELECT DISTINCT category FROM vocabulary ORDER BY category')
    categories = [row[0] for row in cursor.fetchall()]
    for cat in categories:
        cursor.execute('SELECT COUNT(*) FROM vocabulary WHERE category = ?', (cat,))
        count = cursor.fetchone()[0]
        print(f"  • {cat}: {count} từ")
    
    # Bài học 1
    print("\n📖 BÀI 1: CHÀO HỎI")
    print("-" * 80)
    columns, rows = get_vocabulary_by_lesson(1)
    print(tabulate(rows, headers=columns, tablefmt="grid"))
    
    conn.close()

if __name__ == "__main__":
    print_database_info()
    
    # Xuất dữ liệu
    print("\n" + "=" * 80)
    print("XUẤT DỮ LIỆU")
    print("=" * 80)
    export_to_json(r'd:\HSK\hsk_data.json')
    export_to_csv(r'd:\HSK\hsk_vocabulary.csv')
    
    print("\n✅ Hoàn thành!")

