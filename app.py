#!/usr/bin/env python3
import sqlite3, os
from flask import Flask, render_template
from werkzeug.exceptions import abort

def get_db_connection():
    print("DB PATH:", os.path.abspath('database.db'))
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_post(post_id):
    conn = get_db_connection()
    post = conn.execute('SELECT * FROM posts WHERE id = ?',
			(post_id,)).fetchone()
    conn.close()
    if post is None:
        abort(404)
    return post

app = Flask(__name__)

@app.route('/')
def index():
    conn = get_db_connection()
    posts = conn.execute('SELECT * FROM posts').fetchall()
    conn.close()
    return render_template('index.html', posts=posts)

#view single post function
@app.route('/<int:post_id>')  #flask variable rule, ensures content after '/' is positive
def post(post_id):
    post = get_post(post_id)
    return render_template('post.html', post=post)
