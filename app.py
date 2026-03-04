from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect("incident.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS incidents(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            description TEXT,
            priority TEXT,
            status TEXT,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# Dashboard
@app.route("/")
def dashboard():
    conn = sqlite3.connect("incident.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM incidents")
    data = cur.fetchall()
    conn.close()
    return render_template("dashboard.html", incidents=data)

# Add Incident
@app.route("/add", methods=["GET", "POST"])
def add_incident():
    if request.method == "POST":
        title = request.form["title"]
        desc = request.form["description"]
        priority = request.form["priority"]
        status = "Open"
        date = datetime.now().strftime("%Y-%m-%d")

        conn = sqlite3.connect("incident.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO incidents (title, description, priority, status, date) VALUES (?, ?, ?, ?, ?)",
                    (title, desc, priority, status, date))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_incident.html")

# Update Status
@app.route("/update/<int:id>")
def update_status(id):
    conn = sqlite3.connect("incident.db")
    cur = conn.cursor()
    cur.execute("UPDATE incidents SET status='Resolved' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run