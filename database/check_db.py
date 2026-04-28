import sqlite3
import json

DB_PATH = r'G:\Mandarinwell\database\mandarinwell.db'

def check_data():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 查询所有内容
    print("--- 📚 学习内容库概览 ---")
    cursor.execute("SELECT type, content FROM learning_content")
    rows = cursor.fetchall()
    
    if rows:
        print(f"共找到 {len(rows)} 条记录。\n")
        # 打印前 3 条作为示例
        for i, (type_, content) in enumerate(rows[:3]):
            print(f"记录 {i+1} [{type_}]:")
            print(json.loads(content))
            print("-" * 20)
    else:
        print("数据库是空的。")

    conn.close()

if __name__ == '__main__':
    check_data()
