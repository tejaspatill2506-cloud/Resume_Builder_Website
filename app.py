from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------- Database Connection ----------
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# ---------- Create Table ----------
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS portfolio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            skills TEXT,
            projects TEXT,
            education TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# ---------- Home Page ----------
@app.route('/')
def index():
    return render_template('index.html')

# ---------- Form Submission ----------
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    skills = request.form['skills']
    projects = request.form['projects']
    education = request.form['education']

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO portfolio (name, email, skills, projects, education) VALUES (?, ?, ?, ?, ?)',
        (name, email, skills, projects, education)
    )
    conn.commit()
    conn.close()

    return redirect('/portfolio')

# ---------- Portfolio Page ----------
@app.route('/portfolio')
def portfolio():
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM portfolio ORDER BY id DESC LIMIT 1').fetchone()
    conn.close()
    return render_template('portfolio.html', user=user)

# ---------- Run App ----------
if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)

