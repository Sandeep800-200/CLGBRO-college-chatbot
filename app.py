
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import os


import config
import database
import chatbot_core


app = Flask(__name__)
app.config.from_object(config) 

database.init_app(app) 


with app.app_context():
    pass 


def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session or not session['logged_in']:
            flash('Please log in to access this page.', 'warning') 
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# --- Routes ---

@app.route('/')
def index():
    """Renders the home page."""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Handles user registration."""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if not username or not password:
            flash('Username and password are required!', 'danger')
            return redirect(url_for('register'))


        if database.get_user(username):
            flash('Username already exists. Please choose a different one.', 'danger')
            return redirect(url_for('register'))


        hashed_password = generate_password_hash(password)


        database.add_user(username, hashed_password)
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Handles user login."""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = database.get_user(username)

        if user and check_password_hash(user['password'], password):
            session['logged_in'] = True
            session['username'] = user['username'] 
            flash('Login successful!', 'success')
            return redirect(url_for('chatbot'))
        else:
            flash('Invalid username or password.', 'danger')
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/logout')
@login_required 
def logout():
    """Handles user logout."""
    session.pop('logged_in', None)
    session.pop('username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/chatbot')
@login_required 
def chatbot():
    """Renders the chatbot interface."""
    return render_template('chatbot.html', username=session.get('username', 'Guest'))

@app.route('/api/chatbot', methods=['POST'])
@login_required 
def get_chatbot_response():
    """API endpoint for receiving user messages and sending chatbot responses."""
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'response': 'Please enter a message.'}), 400


    chatbot_response_data = chatbot_core.get_chatbot_response(user_message)


    return jsonify({'response': chatbot_response_data})


if __name__ == '__main__':
    
    app.run(debug=True)