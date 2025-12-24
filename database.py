import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('egisf.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            project_name TEXT NOT NULL,
            project_type TEXT NOT NULL,
            overall_score REAL NOT NULL,
            risk_level TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (username) REFERENCES users(username)
        )
    ''')
    
    conn.commit()
    conn.close()

def save_assessment(username, project_name, project_type, overall_score, risk_level):
    conn = sqlite3.connect('egisf.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO assessments (username, project_name, project_type, overall_score, risk_level)
        VALUES (?, ?, ?, ?, ?)
    ''', (username, project_name, project_type, overall_score, risk_level))
    
    conn.commit()
    conn.close()

def get_user_assessments(username):
    conn = sqlite3.connect('egisf.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, project_name, project_type, overall_score, risk_level, created_at
        FROM assessments
        WHERE username = ?
        ORDER BY created_at DESC
    ''', (username,))
    
    assessments = cursor.fetchall()
    conn.close()
    
    return assessments