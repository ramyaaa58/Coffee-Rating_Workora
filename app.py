from flask import Flask, render_template_string, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS coffee (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, votes INTEGER)")
    cur.execute("SELECT COUNT(*) FROM coffee")
    if cur.fetchone()[0] == 0:
        cur.executemany("INSERT INTO coffee (name, votes) VALUES (?, ?)", [("Espresso",0),("Cappuccino",0),("Latte",0),("Americano",0)])
    conn.commit()
    conn.close()

init_db()

html = """
<!DOCTYPE html>
<html>
<head>
<title>Coffee Rating</title>
<style>
body{font-family:Arial;background:linear-gradient(120deg,#00c6ff,#0072ff);text-align:center;color:white}
.card{background:white;color:black;width:300px;margin:20px auto;padding:20px;border-radius:10px;box-shadow:0 4px 10px rgba(0,0,0,0.2)}
button{padding:10px 20px;background:#ff7b00;border:none;border-radius:5px;color:white;cursor:pointer}
</style>
</head>
<body>
<h1>☕ Coffee Rating Application</h1>
{% for c in coffees %}
<div class="card">
<h2>{{c[1]}}</h2>
<p>Votes: {{c[2]}}</p>
<a href="/vote/{{c[0]}}"><button>Vote 👍</button></a>
</div>
{% endfor %}
</body>
</html>
"""

@app.route("/")
def home():
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM coffee")
    data = cur.fetchall()
    conn.close()
    return render_template_string(html, coffees=data)

@app.route("/vote/<int:id>")
def vote(id):
    conn = sqlite3.connect("coffee.db")
    cur = conn.cursor()
    cur.execute("UPDATE coffee SET votes = votes + 1 WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)