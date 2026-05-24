from flask import Flask, render_template, request, redirect, session
from login import check_login
from register import save_user

app = Flask(__name__)
app.secret_key = 'dev-secret-key'
@app.route('/')
def welcome():
    return render_template('welcome.html')
@app.route("/login")
def login():
    error = request.args.get('error')
    success = request.args.get('success')
    return render_template('login.html', error=error, success=success)
@app.route("/register")
def register():
    error = request.args.get('error')
    success = request.args.get('success')
    return render_template('register.html', error=error, success=success)
@app.route("/register", methods=['POST'])
def register_user():
    return save_user()
@app.route("/login_user", methods=['POST'])
def login_user():
    return check_login()
@app.route("/home")
def home():
    return render_template('homepage.html', username=session.get('username'))
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5001)