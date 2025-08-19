

import sqlite3
import os
from flask import current_app, g 
import click



def get_db():
    """
    Establishes a database connection for the current request.
    If a connection already exists, it returns the existing one.
    """
    if 'db' not in g:

        g.db = sqlite3.connect(
            current_app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )

        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    """
    Closes the database connection at the end of a request.
    """
    db = g.pop('db', None)

    if db is not None:
        db.close()

def init_db():
    """
    Initializes the database by executing the schema.sql script.
    This creates the necessary tables (users, chatbot_kb, timetables, courses).
    """
    db = get_db() 


    data_dir = os.path.dirname(current_app.config['DATABASE'])
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    with current_app.open_resource('schema.sql') as f:
        db.executescript(f.read().decode('utf8'))
    db.commit() 
    print("Database initialized/updated successfully.") 



def add_user(username, hashed_password):
    """
    Adds a new user to the 'users' table.
    """
    db = get_db()
    try:
        db.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password)
        )
        db.commit()
        return True
    except sqlite3.IntegrityError: 
        return False

def get_user(username):
    """
    Retrieves a user from the 'users' table by username.
    Returns the user row (as a dictionary-like object) or None if not found.
    """
    db = get_db()
    user = db.execute(
        "SELECT id, username, password FROM users WHERE username = ?", (username,)
    ).fetchone()
    return user



def add_chatbot_entry(category, keywords, answer):
    """
    Adds a new entry to the 'chatbot_kb' table.
    """
    db = get_db()
    db.execute(
        "INSERT INTO chatbot_kb (category, keywords, answer) VALUES (?, ?, ?)",
        (category, keywords, answer)
    )
    db.commit()

def get_chatbot_answer_by_keywords(search_keywords_list):
    """
    Searches the 'chatbot_kb' table for an answer based on a list of keywords.
    This is a basic keyword matching. For more sophisticated matching,
    the logic should reside in chatbot_core.py after fetching data.
    """
    db = get_db()
    for keyword in search_keywords_list:
       
        result = db.execute(
            "SELECT category, answer FROM chatbot_kb WHERE keywords LIKE ? COLLATE NOCASE",
            ('%' + keyword + '%',)
        ).fetchone()
        if result:
            return result 
    return None 



def get_timetable(semester='B.Tech CSE 3rd Sem'):
    """
    Retrieves timetable entries for a specific semester.
    Defaults to 'B.Tech CSE 3rd Sem' if no semester is provided.
    Ordered by day of week and start time.
    """
    db = get_db()

    order_case = """
        CASE day_of_week
            WHEN 'Monday' THEN 1
            WHEN 'Tuesday' THEN 2
            WHEN 'Wednesday' THEN 3
            WHEN 'Thursday' THEN 4
            WHEN 'Friday' THEN 5
            WHEN 'Saturday' THEN 6
            WHEN 'Sunday' THEN 7
        END, start_time
    """
    timetables = db.execute(
        f"SELECT course_code, course_name, day_of_week, start_time, end_time, room_number, instructor FROM timetables WHERE semester = ? ORDER BY {order_case}",
        (semester,)
    ).fetchall()
    return timetables

def get_courses(program='B.Tech CSE', semester='3rd Sem'):
    """
    Retrieves course entries for a specific program and semester.
    Defaults to 'B.Tech CSE' and '3rd Sem' if no program/semester are provided.
    Ordered by course_code.
    """
    db = get_db()
    courses = db.execute(
        "SELECT course_code, course_name, credits, description FROM courses WHERE program = ? AND semester = ? ORDER BY course_code",
        (program, semester)
    ).fetchall()
    return courses


def init_app(app):
    """
    Registers the close_db function to be called when the app context tears down.
    This ensures proper cleanup of database connections.
    """
    app.teardown_appcontext(close_db)

    @app.cli.command('init-db')
    def init_db_command():
        """Clear existing data and create new tables."""
        init_db()
        click.echo('Initialized the database.')