
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "tasks.db"


# =========================
# Database Connection
# =========================

def get_db_connection():

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    return conn


# =========================
# Create Database Table
# =========================

def init_db():

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            description TEXT,

            priority TEXT DEFAULT 'Medium',

            due_date TEXT,

            status TEXT DEFAULT 'Pending'

        )
    """)

    conn.commit()

    conn.close()


# =========================
# Home Page
# =========================

@app.route("/")
def home():

    conn = get_db_connection()

    tasks = conn.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    total_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    completed_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = 'Completed'"
    ).fetchone()[0]

    pending_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE status = 'Pending'"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks
    )


# =========================
# Add Task
# =========================

@app.route("/add", methods=["POST"])
def add_task():

    title = request.form.get("title", "").strip()

    description = request.form.get("description", "").strip()

    priority = request.form.get("priority", "Medium")

    due_date = request.form.get("due_date", "")

    if not title:
        return redirect(url_for("home"))

    if priority not in ["Low", "Medium", "High"]:
        priority = "Medium"

    conn = get_db_connection()

    conn.execute(
        """
        INSERT INTO tasks
        (title, description, priority, due_date)

        VALUES (?, ?, ?, ?)
        """,

        (title, description, priority, due_date)
    )

    conn.commit()

    conn.close()

    return redirect(url_for("home"))


# =========================
# Complete Task
# =========================

@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):

    conn = get_db_connection()

    conn.execute(
        """
        UPDATE tasks

        SET status = 'Completed'

        WHERE id = ?
        """,

        (task_id,)
    )

    conn.commit()

    conn.close()

    return redirect(url_for("home"))


# =========================
# Delete Task
# =========================

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()

    conn.close()

    return redirect(url_for("home"))


# =========================
# Run Application
# =========================

if __name__ == "__main__":

    init_db()

    app.run(debug=True)