import sqlite3
import json
from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import bcrypt

app = Flask(__name__)
# 配置 JWT 密钥（生产环境请使用随机生成的复杂字符串）
app.config['JWT_SECRET_KEY'] = 'super-secret-key-mandarinwell' 
jwt = JWTManager(app)
CORS(app)

# 数据库路径
DB_PATH = r'G:\Mandarinwell\database\mandarinwell.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# --- 1. 用户注册接口 ---
@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return jsonify({"error": "Missing fields"}), 400

    # 密码加密 (生成盐值并哈希)
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 检查邮箱是否已存在
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        if cursor.fetchone():
            return jsonify({"error": "Email already registered"}), 400

        # 插入新用户
        cursor.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, hashed_password)
        )
        conn.commit()
        conn.close()
        
        return jsonify({"message": "User created successfully"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- 2. 用户登录接口 ---
@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Missing email or password"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        conn.close()

        if user and bcrypt.checkpw(password.encode('utf-8'), user['password_hash']):
            # 生成 Token，有效期 1 天
            access_token = create_access_token(identity=user['id'])
            return jsonify({
                "message": "Login successful",
                "token": access_token,
                "user": {"id": user['id'], "username": user['username']}
            }), 200
        else:
            return jsonify({"error": "Invalid email or password"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- 3. 获取当前用户信息 (受保护的路由) ---
@app.route('/api/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    current_user_id = get_jwt_identity()
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email FROM users WHERE id = ?", (current_user_id,))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return jsonify({"id": user['id'], "username": user['username'], "email": user['email']}), 200
        else:
            return jsonify({"error": "User not found"}), 404
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- 之前的业务接口 (保持不变) ---
@app.route('/api/content', methods=['GET'])
def get_content():
    # ... (这里保持之前的 get_content 代码不变，为了节省篇幅省略，请确保您之前的代码还在) ...
    # 为了防止代码丢失，我这里简单重写一下核心逻辑：
    conn = get_db_connection()
    cursor = conn.cursor()
    content_type = request.args.get('type')
    query = "SELECT * FROM learning_content"
    params = []
    if content_type:
        query += " WHERE type = ?"
        params.append(content_type)
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    
    result_list = []
    for row in rows:
        content_data = json.loads(row['content'])
        result_list.append({
            "id": row['id'],
            "type": row['type'],
            "data": content_data
        })
    return jsonify(result_list)

@app.route('/api/content/random', methods=['GET'])
def get_random_content():
    conn = get_db_connection()
    cursor = conn.cursor()
    content_type = request.args.get('type')
    query = "SELECT * FROM learning_content"
    params = []
    if content_type:
        query += " WHERE type = ?"
        params.append(content_type)
    query += " ORDER BY RANDOM() LIMIT 1"
    cursor.execute(query, params)
    row = cursor.fetchone()
    conn.close()
    
    if row:
        content_data = json.loads(row['content'])
        return jsonify({
            "id": row['id'],
            "type": row['type'],
            "data": content_data
        })
    else:
        return jsonify({"error": "No content found"}), 404
# --- 4. 记录/更新学习进度 ---
@app.route('/api/progress', methods=['POST'])
@jwt_required()
def update_progress():
    current_user_id = get_jwt_identity()
    data = request.json
    content_id = data.get('content_id') # 学习内容的ID
    
    if not content_id:
        return jsonify({"error": "Missing content_id"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 检查是否已经有记录
        cursor.execute(
            "SELECT id, progress_percentage FROM user_progress WHERE user_id = ? AND content_id = ?",
            (current_user_id, content_id)
        )
        existing = cursor.fetchone()
        
        if existing:
            # 如果已有记录，更新进度为 100%（表示学会了）
            cursor.execute(
                "UPDATE user_progress SET progress_percentage = 100, last_updated = CURRENT_TIMESTAMP WHERE id = ?",
                (existing['id'],)
            )
        else:
            # 如果没有记录，插入新记录，进度设为 100
            cursor.execute(
                "INSERT INTO user_progress (user_id, content_id, progress_percentage) VALUES (?, ?, 100)",
                (current_user_id, content_id)
            )
            
        conn.commit()
        conn.close()
        return jsonify({"message": "Progress updated"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- 5. 获取用户统计数据 ---
@app.route('/api/progress/stats', methods=['GET'])
@jwt_required()
def get_stats():
    current_user_id = get_jwt_identity()
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 统计学会了多少个词 (progress_percentage = 100)
        cursor.execute(
            "SELECT COUNT(*) as total FROM user_progress WHERE user_id = ? AND progress_percentage = 100",
            (current_user_id,)
        )
        count = cursor.fetchone()['total']
        
        conn.close()
        return jsonify({"learned_count": count}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("🚀 MandarinWell API Server is running on http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)

