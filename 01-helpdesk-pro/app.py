from flask import Flask, request, redirect, render_template_string
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB = Path(__file__).with_name("helpdesk.db")
HTML = '''
<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1">
<title>HelpDesk Pro</title>
<style>
body{font:16px system-ui;background:#f3f5f8;color:#172033;max-width:1000px;margin:35px auto;padding:0 16px}
section{background:white;padding:20px;border-radius:12px;margin:18px 0}
input,select,textarea,button{font:inherit;padding:10px;margin:5px 0;border:1px solid #ccd2dc;border-radius:7px}
input,textarea{width:95%}textarea{height:70px}button{background:#214fc6;color:white;cursor:pointer}
table{width:100%;border-collapse:collapse}td,th{text-align:left;padding:9px;border-bottom:1px solid #ddd}
</style>
<h1>HelpDesk Pro</h1><p>IT support ticket tracker</p>
<section><h2>Create ticket</h2><form method="post" action="/create">
<input name="requester" placeholder="Requester" required>
<input name="title" placeholder="Issue title" required>
<textarea name="description" placeholder="Describe the issue" required></textarea><br>
<select name="priority"><option>Low</option><option selected>Medium</option><option>High</option><option>Urgent</option></select>
<button>Create ticket</button></form></section>
<section><h2>Ticket queue</h2><table><tr><th>ID</th><th>Issue</th><th>Requester</th><th>Priority</th><th>Status</th><th>Update</th></tr>
{% for t in tickets %}<tr><td>{{t[0]}}</td><td>{{t[1]}}<br><small>{{t[2]}}</small></td><td>{{t[3]}}</td><td>{{t[4]}}</td><td>{{t[5]}}</td><td>
<form method="post" action="/update/{{t[0]}}"><select name="status">{% for s in ['Open','In Progress','Resolved'] %}<option {% if t[5]==s %}selected{% endif %}>{{s}}</option>{% endfor %}</select><button>Save</button></form></td></tr>{% endfor %}</table></section>
'''
def db():
    con = sqlite3.connect(DB)
    con.execute('''CREATE TABLE IF NOT EXISTS tickets(
      id INTEGER PRIMARY KEY, title TEXT, description TEXT, requester TEXT,
      priority TEXT, status TEXT DEFAULT 'Open')''')
    return con

@app.get("/")
def home():
    with db() as con:
        tickets = con.execute("SELECT * FROM tickets ORDER BY id DESC").fetchall()
    return render_template_string(HTML, tickets=tickets)

@app.post("/create")
def create():
    requester = request.form.get("requester","").strip()
    title = request.form.get("title","").strip()
    desc = request.form.get("description","").strip()
    priority = request.form.get("priority","Medium")
    if priority not in {"Low","Medium","High","Urgent"}: priority = "Medium"
    if requester and title and desc:
        with db() as con:
            con.execute("INSERT INTO tickets(title,description,requester,priority) VALUES(?,?,?,?)",
                        (title[:120],desc[:2000],requester[:80],priority))
    return redirect("/")

@app.post("/update/<int:ticket_id>")
def update(ticket_id):
    status = request.form.get("status")
    if status in {"Open","In Progress","Resolved"}:
        with db() as con:
            con.execute("UPDATE tickets SET status=? WHERE id=?",(status,ticket_id))
    return redirect("/")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
