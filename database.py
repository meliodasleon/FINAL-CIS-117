# Leonard Lemes Ferreira
# CIS 117 - Final Project
# This file manages the SQLite database.

import sqlite3
import json
from pathlib import Path

DATABASE = Path(__file__).with_name("vocabulary.db")

def create_database():
    """ Create the lessons table if it does not exist"""
    
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    cursor.execute("""
        Create table if not exists lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT,
            topic TEXT,
            vocabulary TEXT,
            score INTEGER,
            total INTEGER
        )               
                   
                   
    """)
    
    connection.commit()
    connection.close()
    
    
def save_lesson(language, topic, vocabulary):
    """ Save the generated vocabulary and return the lesson ID."""
    
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    cursor.execute("""
        INSERT INTO lessons (language, topic, vocabulary)
        VALUES (?, ?, ?)
    """, (language, topic, json.dumps(vocabulary)))
    
    lesson_id = cursor.lastrowid
    
    connection.commit()
    connection.close()
    
    return lesson_id

def save_score(lesson_id, score, total):
    """Save the quiz score for an existing lesson."""
    
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    cursor.execute("""
        UPDATE lessons
        SET score = ?, total = ?
        WHERE id = ?                  
        """, (score, total, lesson_id))
    
    connection.commit()
    connection.close()
    
def get_results():
    """Retrieve all saved lessons and quiz results."""
    
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    cursor.execute("SELECT * FROM lessons ORDER BY id DESC")
    
    results = cursor.fetchall()
    
    connection.close()
    
    return results
    