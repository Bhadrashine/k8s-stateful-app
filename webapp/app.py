from flask import Flask, request, render_template_string
import mysql.connector
import os

app = Flask(__name__)

db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = db.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS todos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    task VARCHAR(255)
)
""")

HTML = """
<h2>Todo App (Kubernetes Stateful Microservice)</h2>
<form method="POST">
    <input type="text" name="task" placeholder="Enter task" required>
    <button type="submit">Add</button>
</form>
<hr>
<ul>
{% for t in todos %}
<li>{{ t[1] }}</li>
{% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task = request.form["task"]
        cursor.execute("INSERT INTO todos (task) VALUES (%s)", (task,))
        db.commit()

    cursor.execute("SELECT * FROM todos")
    todos = cursor.fetchall()
    return render_template_string(HTML, todos=todos)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
