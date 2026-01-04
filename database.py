import sqlite3
import os
from datetime import datetime
from contextlib import contextmanager
from config import Config

def init_db():
    """Inisialisasi database"""
    conn = sqlite3.connect(Config.DATABASE_PATH)
    cursor = conn.cursor()
    
    # Buat tabel kontak
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            ip_address TEXT,
            user_agent TEXT
        )
    ''')
    
    # Buat tabel untuk gallery (opsional)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS gallery (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            image_url TEXT NOT NULL,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Buat tabel users (untuk admin jika diperlukan)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

@contextmanager
def get_db_connection():
    """Context manager untuk koneksi database"""
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Untuk mengakses kolom dengan nama
    try:
        yield conn
    finally:
        conn.close()

def add_contact(name, email, subject, message, ip_address=None, user_agent=None):
    """Tambahkan pesan kontak ke database"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO contacts (name, email, subject, message, ip_address, user_agent)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, email, subject, message, ip_address, user_agent))
        conn.commit()
        return cursor.lastrowid

def get_contacts(limit=100):
    """Ambil semua kontak (untuk admin)"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM contacts 
            ORDER BY created_at DESC 
            LIMIT ?
        ''', (limit,))
        return cursor.fetchall()

def add_gallery_item(title, description, image_url, category):
    """Tambahkan item ke gallery"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO gallery (title, description, image_url, category)
            VALUES (?, ?, ?, ?)
        ''', (title, description, image_url, category))
        conn.commit()
        return cursor.lastrowid

def get_gallery_items(limit=20):
    """Ambil semua item gallery"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM gallery 
            ORDER BY created_at DESC 
            LIMIT ?
        ''', (limit,))
        return cursor.fetchall()
