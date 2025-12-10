"""
Tạo database SQLite mẫu cho ứng dụng học tiếng Trung HSK1
Dựa trên cấu trúc tiêu chuẩn HSK Level 1
"""

import sqlite3
import json
from datetime import datetime

# Dữ liệu mẫu HSK1 - 150 từ vựng cơ bản
HSK1_VOCABULARY = [
    # Bài 1: Chào hỏi
    {"chinese": "你好", "pinyin": "nǐ hǎo", "vietnamese": "Xin chào", "english": "Hello", "hsk_level": 1, "category": "Greeting"},
    {"chinese": "我", "pinyin": "wǒ", "vietnamese": "Tôi", "english": "I/Me", "hsk_level": 1, "category": "Pronoun"},
    {"chinese": "是", "pinyin": "shì", "vietnamese": "Là", "english": "To be", "hsk_level": 1, "category": "Verb"},
    {"chinese": "学生", "pinyin": "xuésheng", "vietnamese": "Học sinh", "english": "Student", "hsk_level": 1, "category": "Noun"},
    {"chinese": "老师", "pinyin": "lǎoshī", "vietnamese": "Giáo viên", "english": "Teacher", "hsk_level": 1, "category": "Noun"},
    
    # Bài 2: Giới thiệu
    {"chinese": "名字", "pinyin": "míngzi", "vietnamese": "Tên", "english": "Name", "hsk_level": 1, "category": "Noun"},
    {"chinese": "叫", "pinyin": "jiào", "vietnamese": "Gọi là", "english": "To call", "hsk_level": 1, "category": "Verb"},
    {"chinese": "中国", "pinyin": "Zhōngguó", "vietnamese": "Trung Quốc", "english": "China", "hsk_level": 1, "category": "Noun"},
    {"chinese": "越南", "pinyin": "Yuènán", "vietnamese": "Việt Nam", "english": "Vietnam", "hsk_level": 1, "category": "Noun"},
    {"chinese": "哪", "pinyin": "nǎ", "vietnamese": "Nào", "english": "Which", "hsk_level": 1, "category": "Question"},
    
    # Bài 3: Gia đình
    {"chinese": "爸爸", "pinyin": "bàba", "vietnamese": "Bố", "english": "Father", "hsk_level": 1, "category": "Family"},
    {"chinese": "妈妈", "pinyin": "māma", "vietnamese": "Mẹ", "english": "Mother", "hsk_level": 1, "category": "Family"},
    {"chinese": "哥哥", "pinyin": "gēge", "vietnamese": "Anh trai", "english": "Older brother", "hsk_level": 1, "category": "Family"},
    {"chinese": "妹妹", "pinyin": "mèimei", "vietnamese": "Em gái", "english": "Younger sister", "hsk_level": 1, "category": "Family"},
    {"chinese": "家", "pinyin": "jiā", "vietnamese": "Nhà", "english": "Home/Family", "hsk_level": 1, "category": "Noun"},
    
    # Bài 4: Số đếm
    {"chinese": "一", "pinyin": "yī", "vietnamese": "Một", "english": "One", "hsk_level": 1, "category": "Number"},
    {"chinese": "二", "pinyin": "èr", "vietnamese": "Hai", "english": "Two", "hsk_level": 1, "category": "Number"},
    {"chinese": "三", "pinyin": "sān", "vietnamese": "Ba", "english": "Three", "hsk_level": 1, "category": "Number"},
    {"chinese": "四", "pinyin": "sì", "vietnamese": "Bốn", "english": "Four", "hsk_level": 1, "category": "Number"},
    {"chinese": "五", "pinyin": "wǔ", "vietnamese": "Năm", "english": "Five", "hsk_level": 1, "category": "Number"},
    
    # Bài 5: Thực phẩm
    {"chinese": "吃", "pinyin": "chī", "vietnamese": "Ăn", "english": "To eat", "hsk_level": 1, "category": "Verb"},
    {"chinese": "米饭", "pinyin": "mǐfàn", "vietnamese": "Cơm", "english": "Rice", "hsk_level": 1, "category": "Food"},
    {"chinese": "面条", "pinyin": "miàntiáo", "vietnamese": "Mì", "english": "Noodles", "hsk_level": 1, "category": "Food"},
    {"chinese": "水", "pinyin": "shuǐ", "vietnamese": "Nước", "english": "Water", "hsk_level": 1, "category": "Drink"},
    {"chinese": "茶", "pinyin": "chá", "vietnamese": "Trà", "english": "Tea", "hsk_level": 1, "category": "Drink"},
    
    # Bài 6: Thời gian
    {"chinese": "今天", "pinyin": "jīntiān", "vietnamese": "Hôm nay", "english": "Today", "hsk_level": 1, "category": "Time"},
    {"chinese": "明天", "pinyin": "míngtiān", "vietnamese": "Ngày mai", "english": "Tomorrow", "hsk_level": 1, "category": "Time"},
    {"chinese": "昨天", "pinyin": "zuótiān", "vietnamese": "Hôm qua", "english": "Yesterday", "hsk_level": 1, "category": "Time"},
    {"chinese": "点", "pinyin": "diǎn", "vietnamese": "Giờ", "english": "O'clock", "hsk_level": 1, "category": "Time"},
    {"chinese": "分钟", "pinyin": "fēnzhōng", "vietnamese": "Phút", "english": "Minute", "hsk_level": 1, "category": "Time"},
]

# Dữ liệu bài học
LESSONS = [
    {"id": 1, "title": "Bài 1: Chào hỏi", "description": "Học cách chào hỏi cơ bản", "hsk_level": 1, "vocab_count": 5},
    {"id": 2, "title": "Bài 2: Giới thiệu", "description": "Giới thiệu bản thân", "hsk_level": 1, "vocab_count": 5},
    {"id": 3, "title": "Bài 3: Gia đình", "description": "Từ vựng về gia đình", "hsk_level": 1, "vocab_count": 5},
    {"id": 4, "title": "Bài 4: Số đếm", "description": "Học các con số", "hsk_level": 1, "vocab_count": 5},
    {"id": 5, "title": "Bài 5: Thực phẩm", "description": "Từ vựng về thực phẩm", "hsk_level": 1, "vocab_count": 5},
    {"id": 6, "title": "Bài 6: Thời gian", "description": "Từ vựng về thời gian", "hsk_level": 1, "vocab_count": 5},
]

def create_database(db_path):
    """Tạo database SQLite với cấu trúc đầy đủ"""
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("=" * 80)
    print("TẠO DATABASE SQLITE CHO HSK1")
    print("=" * 80)
    
    # 1. Bảng Vocabulary (Từ vựng)
    print("\n[1/6] Tạo bảng vocabulary...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chinese TEXT NOT NULL UNIQUE,
            pinyin TEXT NOT NULL,
            vietnamese TEXT NOT NULL,
            english TEXT,
            hsk_level INTEGER NOT NULL,
            category TEXT,
            example_sentence TEXT,
            audio_url TEXT,
            image_url TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 2. Bảng Lessons (Bài học)
    print("[2/6] Tạo bảng lessons...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            hsk_level INTEGER NOT NULL,
            order_index INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 3. Bảng Lesson_Vocabulary (Liên kết bài học - từ vựng)
    print("[3/6] Tạo bảng lesson_vocabulary...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lesson_vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lesson_id INTEGER NOT NULL,
            vocabulary_id INTEGER NOT NULL,
            order_index INTEGER,
            FOREIGN KEY(lesson_id) REFERENCES lessons(id),
            FOREIGN KEY(vocabulary_id) REFERENCES vocabulary(id),
            UNIQUE(lesson_id, vocabulary_id)
        )
    ''')
    
    # 4. Bảng Users (Người dùng)
    print("[4/6] Tạo bảng users...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 5. Bảng User_Progress (Tiến độ học)
    print("[5/6] Tạo bảng user_progress...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            vocabulary_id INTEGER NOT NULL,
            is_learned BOOLEAN DEFAULT 0,
            times_reviewed INTEGER DEFAULT 0,
            times_correct INTEGER DEFAULT 0,
            times_wrong INTEGER DEFAULT 0,
            last_reviewed TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id),
            FOREIGN KEY(vocabulary_id) REFERENCES vocabulary(id),
            UNIQUE(user_id, vocabulary_id)
        )
    ''')
    
    # 6. Bảng Exercises (Bài tập)
    print("[6/6] Tạo bảng exercises...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS exercises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lesson_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            question TEXT NOT NULL,
            options TEXT,
            correct_answer TEXT NOT NULL,
            explanation TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(lesson_id) REFERENCES lessons(id)
        )
    ''')
    
    # Chèn dữ liệu
    print("\n" + "=" * 80)
    print("CHÈN DỮ LIỆU MẪU")
    print("=" * 80)
    
    # Chèn từ vựng
    print(f"\n✓ Chèn {len(HSK1_VOCABULARY)} từ vựng...")
    for vocab in HSK1_VOCABULARY:
        cursor.execute('''
            INSERT OR IGNORE INTO vocabulary 
            (chinese, pinyin, vietnamese, english, hsk_level, category)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (vocab['chinese'], vocab['pinyin'], vocab['vietnamese'], 
              vocab['english'], vocab['hsk_level'], vocab['category']))
    
    # Chèn bài học
    print(f"✓ Chèn {len(LESSONS)} bài học...")
    for lesson in LESSONS:
        cursor.execute('''
            INSERT OR IGNORE INTO lessons 
            (id, title, description, hsk_level, order_index)
            VALUES (?, ?, ?, ?, ?)
        ''', (lesson['id'], lesson['title'], lesson['description'], 
              lesson['hsk_level'], lesson['id']))
    
    # Liên kết bài học với từ vựng
    print("✓ Liên kết bài học với từ vựng...")
    cursor.execute('SELECT id FROM vocabulary ORDER BY id')
    vocab_ids = [row[0] for row in cursor.fetchall()]
    
    vocab_per_lesson = len(vocab_ids) // len(LESSONS)
    for lesson_idx, lesson in enumerate(LESSONS):
        start_idx = lesson_idx * vocab_per_lesson
        end_idx = start_idx + vocab_per_lesson if lesson_idx < len(LESSONS) - 1 else len(vocab_ids)
        
        for order_idx, vocab_id in enumerate(vocab_ids[start_idx:end_idx]):
            cursor.execute('''
                INSERT OR IGNORE INTO lesson_vocabulary 
                (lesson_id, vocabulary_id, order_index)
                VALUES (?, ?, ?)
            ''', (lesson['id'], vocab_id, order_idx + 1))
    
    conn.commit()
    
    # Thống kê
    print("\n" + "=" * 80)
    print("THỐNG KÊ DATABASE")
    print("=" * 80)
    
    cursor.execute('SELECT COUNT(*) FROM vocabulary')
    vocab_count = cursor.fetchone()[0]
    print(f"✓ Tổng từ vựng: {vocab_count}")
    
    cursor.execute('SELECT COUNT(*) FROM lessons')
    lesson_count = cursor.fetchone()[0]
    print(f"✓ Tổng bài học: {lesson_count}")
    
    cursor.execute('SELECT COUNT(*) FROM lesson_vocabulary')
    link_count = cursor.fetchone()[0]
    print(f"✓ Tổng liên kết: {link_count}")
    
    # Hiển thị một số dữ liệu mẫu
    print("\n" + "=" * 80)
    print("DỮ LIỆU MẪU")
    print("=" * 80)
    
    print("\n📚 Bài học:")
    cursor.execute('SELECT id, title FROM lessons LIMIT 3')
    for row in cursor.fetchall():
        print(f"  {row[0]}. {row[1]}")
    
    print("\n📝 Từ vựng (5 từ đầu tiên):")
    cursor.execute('SELECT chinese, pinyin, vietnamese FROM vocabulary LIMIT 5')
    for row in cursor.fetchall():
        print(f"  {row[0]} ({row[1]}) - {row[2]}")
    
    conn.close()
    print("\n" + "=" * 80)
    print(f"✅ Database đã được tạo thành công: {db_path}")
    print("=" * 80)

if __name__ == "__main__":
    db_path = r'd:\HSK\hsk_learning.db'
    create_database(db_path)

