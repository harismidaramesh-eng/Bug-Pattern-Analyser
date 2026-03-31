"""
Database models for Bug Pattern Analyzer
Handles all database operations for bugs
"""

import sqlite3
from datetime import datetime
from contextlib import contextmanager


DB_PATH = 'database.db'


@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


def init_db():
    """Initialize the database with tables"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS bugs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                module TEXT NOT NULL,
                severity TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()


def add_bug(title, description, module, severity):
    """
    Add a new bug to the database
    
    Args:
        title (str): Bug title
        description (str): Bug description
        module (str): Module affected
        severity (str): Bug severity level
    
    Returns:
        int: ID of inserted bug
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO bugs (title, description, module, severity, timestamp)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
        ''', (title, description, module, severity))
        conn.commit()
        return cursor.lastrowid


def get_all_bugs():
    """
    Retrieve all bugs from the database
    
    Returns:
        list: List of bug dictionaries
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM bugs ORDER BY timestamp DESC')
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


def get_bugs_by_module(module):
    """
    Retrieve bugs filtered by module
    
    Args:
        module (str): Module name to filter by
    
    Returns:
        list: List of bug dictionaries
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            'SELECT * FROM bugs WHERE module = ? ORDER BY timestamp DESC',
            (module,)
        )
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


def get_bugs_by_severity(severity):
    """
    Retrieve bugs filtered by severity
    
    Args:
        severity (str): Severity level to filter by
    
    Returns:
        list: List of bug dictionaries
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            'SELECT * FROM bugs WHERE severity = ? ORDER BY timestamp DESC',
            (severity,)
        )
        rows = cursor.fetchall()
        return [dict(row) for row in rows]


def get_bug_by_id(bug_id):
    """
    Retrieve a single bug by ID
    
    Args:
        bug_id (int): Bug ID
    
    Returns:
        dict: Bug data or None
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM bugs WHERE id = ?', (bug_id,))
        row = cursor.fetchone()
        return dict(row) if row else None


def get_bug_count():
    """
    Get total number of bugs in database
    
    Returns:
        int: Total bug count
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) as count FROM bugs')
        result = cursor.fetchone()
        return result['count']
