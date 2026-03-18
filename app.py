from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

# tasksというDBが用意されているためそこからデータを取得する
db = "tasks.db"

# GET：DBから情報を取得する
@app.route('/tasks', methods=['GET'])
def get_tasks():
    # DBとの接続を作り、中身を取得する。
    conn = sqlite3.connect(db)
    tasks = conn.execute("SELECT id, title, deadline, completed FROM tasks").fetchall()
    # 接続を切ることを忘れない。
    conn.close()
    # 予め定めたjsonの形式で返す。
    return jsonify([{
        "id": t[0],
        "title": t[1],
        "deadline": t[2],
        "completed": t[3]
    } for t in tasks])

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()
    title = data["title"]
    deadline = str(data["deadline"])
    user_id = data["user_id"]
    conn = sqlite3.connect(db)
    # 他は勝手に決まるのでtitle, deadlineのみ
    conn.execute("INSERT INTO tasks (title, deadline, user_id) VALUES (?, ?, ?)", (title, deadline, user_id))
    conn.commit()
    task_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    conn.close()
    return jsonify([{
        "id": task_id,
        "user_id": user_id,
        "title": title,
        "deadline": deadline,
    }])

@app.route('/tasks/<int: id>', methods=['DELETE'])
def del_tasks(id):
    conn = sqlite3.connect(db)
    conn.execute("DELETE FROM tasks WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "削除しました"})
