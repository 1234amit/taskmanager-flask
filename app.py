from flask import Flask, request, jsonify
import sqlite3
from models import create_table, connect

app = Flask(__name__)
create_table()

@app.route("/")
def home():
    return jsonify({"message":"Task Manager API Running"})


# create task
@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.json

    title = data["title"]
    description = data["description"]
    status = data["status"]

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks(title, description, status) VALUES (?, ?, ?)",
        (title, description, status)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Task Created Successfully"})

@app.route("/tasks", methods=["GET"])
def get_tasks():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()
    result = []

    for task in tasks:
        result.append({
            "id": task[0],
            "title": task[1],
            "description": task[2],
            "status": task[3]
        })

    return jsonify(result)

@app.route("/tasks/<int:id>", methods=["GET"])
def get_task(id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id=?", (id,))
    task = cursor.fetchone()   # ✅ FIXED

    conn.close()

    return jsonify({
        "id": task[0],
        "title": task[1],
        "description": task[2],
        "status": task[3]
    })


#update task
@app.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):

    data = request.json

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET title=?, description=?, status=?
        WHERE id=?
    """, (data["title"], data["description"], data["status"], id))

    conn.commit()
    conn.close()

    return jsonify({"message": "Task Updated Successfully"})


# Delete Task
@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return jsonify({"message": "Task Deleted Successfully"})


if __name__ == "__main__":
    app.run(debug=True)
