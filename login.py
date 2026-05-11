from flask import request, redirect, session
import sqlite3
def check_login():
    username = request.form.get('username')
    password = request.form.get('password')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    conn.close()
    if user:
        session['username'] = username
        return redirect('/home')
    else:
        return redirect('/login?error=Invalid credentials')