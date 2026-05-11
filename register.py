from flask import request, redirect
import sqlite3

def save_user():
    username = request.form.get('username')
    password = request.form.get('password')
    dob = request.form.get('dob')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            dob TEXT
        )
    ''')
    try:
        cursor.execute("INSERT INTO users (username, password, dob) VALUES (?, ?, ?)",
                       (username, password, dob))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return redirect('/register?error=Username%20taken')
    conn.close()
    return redirect('/login?success=Registration%20successful')