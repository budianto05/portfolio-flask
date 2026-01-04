import os
from datetime import timedelta

# Konfigurasi keamanan
class Config:
    # Kunci rahasia - gunakan environment variable di production
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'kunci-rahasia-kuat-ubah-ini-di-production'
    
    # Keamanan tambahan
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Perlindungan CSRF
    WTF_CSRF_ENABLED = True
    WTF_CSRF_SECRET_KEY = os.environ.get('CSRF_SECRET') or 'csrf-secret-key-ubah-ini'
    
    # Database
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'portfolio.db')
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{DATABASE_PATH}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Rate limiting untuk form kontak
    RATELIMIT_DEFAULT = "5 per hour"
    
    # Upload settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
