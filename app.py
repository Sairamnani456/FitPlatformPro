import sqlite3
from flask import Flask, request, render_template

app = Flask(__name__)

conn = sqlite3.connect("workouts.db", check_same_thread=False)

conn.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    activity TEXT NOT NULL,
    department TEXT,
    energy_level TEXT
)
""")
conn.commit()

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        workout = request.form.get("workout", "").strip()
        department = request.form.get("department", "").strip()
        energy_level = request.form.get("energy_level", "").strip()

        if workout:
            conn.execute(
                "INSERT INTO logs (activity, department, energy_level) VALUES (?, ?, ?)",
                (workout, department, energy_level)
            )
            conn.commit()
            message = f"You logged: {workout}"

    cursor = conn.execute(
        "SELECT activity, department, energy_level FROM logs ORDER BY id DESC"
    )
    rows = cursor.fetchall()

    return render_template("index.html", message=message, rows=rows)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)