import sqlite3
import json
import os

# 定义路径
BASE_DIR = r'G:\Mandarinwell'
DB_PATH = os.path.join(BASE_DIR, 'database', 'mandarinwell.db')
JSON_PATH = os.path.join(BASE_DIR, 'skills', 'learning_content_generated.json')

def init_database():
    print("🚀 正在初始化数据库...")
    
    # 1. 连接数据库（如果不存在会自动创建）
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 2. 创建表结构
    # --- 用户表 ---
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # --- 学习内容表 ---
    # 使用 TEXT 类型存储 JSON 字符串（SQLite 没有 JSONB，但 TEXT 足够用了）
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS learning_content (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # --- 用户进度表 ---
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            content_id INTEGER,
            progress_percentage INTEGER DEFAULT 0,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id),
            FOREIGN KEY(content_id) REFERENCES learning_content(id)
        )
    ''')
    
    # 3. 读取 JSON 数据并导入
    if not os.path.exists(JSON_PATH):
        print(f"❌ 错误：找不到数据文件 {JSON_PATH}")
        return

    with open(JSON_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 导入拼音
    for item in data.get('pinyin', []):
        cursor.execute('INSERT INTO learning_content (type, content) VALUES (?, ?)', 
                      ('pinyin', json.dumps(item, ensure_ascii=False)))

    # 导入词汇
    for item in data.get('vocabulary', []):
        cursor.execute('INSERT INTO learning_content (type, content) VALUES (?, ?)', 
                      ('vocabulary', json.dumps(item, ensure_ascii=False)))

    # 导入语法
    for item in data.get('grammar', []):
        cursor.execute('INSERT INTO learning_content (type, content) VALUES (?, ?)', 
                      ('grammar', json.dumps(item, ensure_ascii=False)))

    # 提交更改并关闭
    conn.commit()
    conn.close()
    
    print(f"✅ 数据库创建成功！")
    print(f"📂 数据库文件位置: {DB_PATH}")
    print(f"📊 已导入内容：拼音、词汇、语法。")

if __name__ == '__main__':
    init_database()
