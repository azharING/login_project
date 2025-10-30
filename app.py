
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ---- Création de la base de données (si elle n'existe pas) ----
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# ---- Page d'accueil ----
@app.route('/')
def home():
    return render_template('home.html')

# ---- Page d'inscription ----
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
        conn.commit()
        conn.close()

        return redirect(url_for('login'))
    return render_template('register.html')

# ---- Page de connexion ----
@app.route('/login', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            message = f'Bienvenue {username} '
        else:
            message = 'Nom d’utilisateur ou mot de passe incorrect.'
    return render_template('login.html', message=message)

if __name__ == '__main__':
    init_db()  # Crée la base de données une seule fois
    app.run(debug=True)