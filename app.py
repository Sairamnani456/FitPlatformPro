import sqlite3
from flask import Flask, request

app = Flask(__name__)

# connect to SQLite database (file will be created if it does not exist)
conn = sqlite3.connect("workouts.db", check_same_thread=False)

# make sure table exists
conn.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    activity TEXT NOT NULL
)
""")
conn.commit()

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        workout = request.form.get("workout", "").strip()
        if workout:
            conn.execute("INSERT INTO logs (activity) VALUES (?)", (workout,))
            conn.commit()
            message = f"You logged: {workout}"

    # read all workouts from database
    cursor = conn.execute("SELECT activity FROM logs ORDER BY id DESC")
    rows = cursor.fetchall()
    items = "".join(f"<li>{r[0]}</li>" for r in rows)

    return f"""
    <h1>FitPlatformPro</h1>
    <p><a href="/about">About this app</a></p>

    <h2>Log a workout</h2>
    <form method="post">
        <label>Workout:</label>
        <input name="workout">
        <button type="submit">Log</button>
    </form>
    <p>{message}</p>

    <h2>All workouts</h2>
    <ul>
        {items}
    </ul>
    """

@app.route("/about")
def about():
    return """
    <h1>About FitPlatformPro</h1>
    <p>This is a beginner Platform Engineering project.</p>
    <p>It uses Flask + SQLite (database) and soon Docker + CI/CD.</p>
    <p><a href="/">Back to home</a></p>
    """

if __name__ == "__main__":
    app.run(debug=True)