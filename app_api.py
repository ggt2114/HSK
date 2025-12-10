"""
API đơn giản cho HSK Learning App
Sử dụng Flask để cung cấp endpoints
"""

from flask import Flask, jsonify, request
import sqlite3
from datetime import datetime

app = Flask(__name__)
db_path = r'd:\HSK\hsk_learning.db'

def get_db():
    """Kết nối database"""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

# ==================== ENDPOINTS ====================

@app.route('/api/lessons', methods=['GET'])
def get_lessons():
    """Lấy tất cả bài học"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM lessons ORDER BY id')
    lessons = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(lessons)

@app.route('/api/lessons/<int:lesson_id>', methods=['GET'])
def get_lesson(lesson_id):
    """Lấy chi tiết một bài học"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Lấy thông tin bài học
    cursor.execute('SELECT * FROM lessons WHERE id = ?', (lesson_id,))
    lesson = dict(cursor.fetchone() or {})
    
    # Lấy từ vựng của bài học
    cursor.execute('''
        SELECT v.* FROM vocabulary v
        JOIN lesson_vocabulary lv ON v.id = lv.vocabulary_id
        WHERE lv.lesson_id = ?
        ORDER BY lv.order_index
    ''', (lesson_id,))
    
    lesson['vocabulary'] = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(lesson) if lesson else jsonify({'error': 'Not found'}), 404

@app.route('/api/vocabulary', methods=['GET'])
def get_vocabulary():
    """Lấy tất cả từ vựng"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Hỗ trợ filter theo category
    category = request.args.get('category')
    hsk_level = request.args.get('hsk_level')
    
    query = 'SELECT * FROM vocabulary WHERE 1=1'
    params = []
    
    if category:
        query += ' AND category = ?'
        params.append(category)
    
    if hsk_level:
        query += ' AND hsk_level = ?'
        params.append(int(hsk_level))
    
    query += ' ORDER BY id'
    
    cursor.execute(query, params)
    vocabulary = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(vocabulary)

@app.route('/api/vocabulary/<int:vocab_id>', methods=['GET'])
def get_vocabulary_item(vocab_id):
    """Lấy chi tiết một từ vựng"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM vocabulary WHERE id = ?', (vocab_id,))
    vocab = dict(cursor.fetchone() or {})
    conn.close()
    
    return jsonify(vocab) if vocab else jsonify({'error': 'Not found'}), 404

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Lấy danh sách danh mục"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT category FROM vocabulary ORDER BY category')
    categories = [row[0] for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(categories)

@app.route('/api/users', methods=['POST'])
def create_user():
    """Tạo người dùng mới"""
    data = request.json
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO users (username, email)
            VALUES (?, ?)
        ''', (data.get('username'), data.get('email')))
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        
        return jsonify({'id': user_id, 'message': 'User created'}), 201
    except sqlite3.IntegrityError as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

@app.route('/api/users/<int:user_id>/progress', methods=['GET'])
def get_user_progress(user_id):
    """Lấy tiến độ học của người dùng"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT up.*, v.chinese, v.pinyin, v.vietnamese
        FROM user_progress up
        JOIN vocabulary v ON up.vocabulary_id = v.id
        WHERE up.user_id = ?
        ORDER BY up.last_reviewed DESC
    ''', (user_id,))
    
    progress = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(progress)

@app.route('/api/users/<int:user_id>/progress', methods=['POST'])
def update_user_progress(user_id):
    """Cập nhật tiến độ học"""
    data = request.json
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO user_progress 
            (user_id, vocabulary_id, is_learned, times_reviewed, times_correct, times_wrong, last_reviewed)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id, vocabulary_id) DO UPDATE SET
            times_reviewed = times_reviewed + 1,
            times_correct = times_correct + ?,
            times_wrong = times_wrong + ?,
            last_reviewed = ?
        ''', (
            user_id, data.get('vocabulary_id'), data.get('is_learned', 0),
            1, data.get('times_correct', 0), data.get('times_wrong', 0), datetime.now(),
            data.get('times_correct', 0), data.get('times_wrong', 0), datetime.now()
        ))
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'Progress updated'}), 200
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Lấy thống kê database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) FROM vocabulary')
    vocab_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM lessons')
    lesson_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM users')
    user_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM user_progress WHERE is_learned = 1')
    learned_count = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total_vocabulary': vocab_count,
        'total_lessons': lesson_count,
        'total_users': user_count,
        'total_learned': learned_count
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Kiểm tra sức khỏe API"""
    return jsonify({'status': 'OK', 'message': 'HSK Learning API is running'})

@app.route('/api/book/pages', methods=['GET'])
def get_book_pages():
    """Lấy danh sách tất cả các trang sách"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT page_number, substr(content, 1, 100) as preview FROM book_pages ORDER BY page_number')
    pages = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(pages)

@app.route('/api/book/pages/<int:page_num>', methods=['GET'])
def get_book_page_detail(page_num):
    """Lấy nội dung chi tiết một trang"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM book_pages WHERE page_number = ?', (page_num,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return jsonify(dict(row))
    return jsonify({'error': 'Page not found'}), 404

@app.route('/api/book/search', methods=['GET'])
def search_book():
    """Tìm kiếm nội dung trong sách"""
    query = request.args.get('q', '')
    if not query:
        return jsonify([])
        
    conn = get_db()
    cursor = conn.cursor()
    # Tìm kiếm đơn giản sử dụng LIKE
    search_pattern = f'%{query}%'
    cursor.execute('''
        SELECT page_number, content 
        FROM book_pages 
        WHERE content LIKE ? 
        ORDER BY page_number
    ''', (search_pattern,))
    
    results = []
    for row in cursor.fetchall():
        # Highlight hoặc cắt ngắn nội dung kết quả nếu cần
        content = row['content']
        # Chỉ lấy một đoạn xung quanh từ khóa (đơn giản hóa)
        idx = content.find(query)
        start = max(0, idx - 50)
        end = min(len(content), idx + len(query) + 50)
        snippet = "..." + content[start:end] + "..."
        
        results.append({
            'page_number': row['page_number'],
            'snippet': snippet,
            'match_count': content.count(query)
        })
        
    conn.close()
    return jsonify(results)

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("=" * 80)
    print("HSK LEARNING APP - API SERVER")
    print("=" * 80)
    print("\n🚀 Khởi động server...")
    print("\n📚 Endpoints:")
    print("  GET  /api/lessons              - Lấy tất cả bài học")
    print("  GET  /api/lessons/<id>         - Lấy chi tiết bài học")
    print("  GET  /api/vocabulary           - Lấy tất cả từ vựng")
    print("  GET  /api/vocabulary/<id>      - Lấy chi tiết từ vựng")
    print("  GET  /api/categories           - Lấy danh sách danh mục")
    print("  POST /api/users                - Tạo người dùng")
    print("  GET  /api/users/<id>/progress  - Lấy tiến độ học")
    print("  POST /api/users/<id>/progress  - Cập nhật tiến độ")
    print("  GET  /api/stats                - Lấy thống kê")
    print("  GET  /api/health               - Kiểm tra sức khỏe")
    print("  GET  /api/book/pages           - Xem toàn bộ sách (preview)")
    print("  GET  /api/book/pages/<page>    - Xem chi tiết trang")
    print("  GET  /api/book/search?q=...    - Tìm kiếm trong sách")
    print("\n" + "=" * 80)
    print("🌐 Server chạy tại: http://localhost:5000")
    print("=" * 80 + "\n")
    
    app.run(debug=True, host='localhost', port=5000)

