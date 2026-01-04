from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_wtf import FlaskForm
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from wtforms import StringField, TextAreaField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional
import os
import html
from datetime import datetime
from config import Config
import database

# Inisialisasi Flask
app = Flask(__name__)
app.config.from_object(Config)

# Rate Limiter untuk keamanan
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

# Form untuk kontak
class ContactForm(FlaskForm):
    name = StringField('Nama', validators=[
        DataRequired(message='Nama wajib diisi'),
        Length(min=2, max=100, message='Nama harus 2-100 karakter')
    ])
    email = StringField('Email', validators=[
        DataRequired(message='Email wajib diisi'),
        Email(message='Format email tidak valid'),
        Length(max=120)
    ])
    subject = StringField('Subjek', validators=[
        DataRequired(message='Subjek wajib diisi'),
        Length(min=3, max=200, message='Subjek harus 3-200 karakter')
    ])
    message = TextAreaField('Pesan', validators=[
        DataRequired(message='Pesan wajib diisi'),
        Length(min=10, max=2000, message='Pesan harus 10-2000 karakter')
    ])
    submit = SubmitField('Kirim Pesan')

# Halaman Home
@app.route('/')
def home():
    return render_template('home.html', 
                         title="Home - Portfolio Saya",
                         year=datetime.now().year)

# Halaman About
@app.route('/about')
def about():
    skills = [
        {"name": "Python", "level": 90},
        {"name": "Flask", "level": 85},
        {"name": "JavaScript", "level": 80},
        {"name": "HTML/CSS", "level": 95},
        {"name": "SQL", "level": 75},
        {"name": "Git", "level": 70}
    ]
    return render_template('about.html', 
                         title="Tentang Saya",
                         skills=skills,
                         year=datetime.now().year)

# Halaman Gallery
@app.route('/gallery')
def gallery():
    # Ambil data gallery dari database
    gallery_items = database.get_gallery_items()
    
    # Jika belum ada data, gunakan sample data
    if not gallery_items:
        gallery_items = [
            {"id": 1, "title": "Project 1", "description": "Deskripsi project pertama", "image_url": "https://via.placeholder.com/300x200", "category": "Web"},
            {"id": 2, "title": "Project 2", "description": "Deskripsi project kedua", "image_url": "https://via.placeholder.com/300x200", "category": "Mobile"},
            {"id": 3, "title": "Project 3", "description": "Deskripsi project ketiga", "image_url": "https://via.placeholder.com/300x200", "category": "Design"},
            {"id": 4, "title": "Project 4", "description": "Deskripsi project keempat", "image_url": "https://via.placeholder.com/300x200", "category": "Web"},
            {"id": 5, "title": "Project 5", "description": "Deskripsi project kelima", "image_url": "https://via.placeholder.com/300x200", "category": "Mobile"},
            {"id": 6, "title": "Project 6", "description": "Deskripsi project keenam", "image_url": "https://via.placeholder.com/300x200", "category": "Design"}
        ]
    
    return render_template('gallery.html', 
                         title="Gallery - Portfolio Saya",
                         gallery_items=gallery_items,
                         year=datetime.now().year)

# Halaman Kontak
@app.route('/contact', methods=['GET', 'POST'])
@limiter.limit("5 per hour")
def contact():
    form = ContactForm()
    
    if request.method == 'POST' and form.validate_on_submit():
        try:
            # Sanitasi input untuk keamanan
            name = html.escape(form.name.data.strip())
            email = html.escape(form.email.data.strip())
            subject = html.escape(form.subject.data.strip())
            message = html.escape(form.message.data.strip())
            
            # Dapatkan informasi client untuk logging
            ip_address = request.remote_addr
            user_agent = request.headers.get('User-Agent', 'Unknown')
            
            # Simpan ke database
            database.add_contact(name, email, subject, message, ip_address, user_agent)
            
            flash('Pesan Anda berhasil dikirim! Saya akan membalas secepatnya.', 'success')
            return redirect(url_for('contact'))
            
        except Exception as e:
            app.logger.error(f"Error saving contact: {str(e)}")
            flash('Terjadi kesalahan. Silakan coba lagi nanti.', 'error')
    
    return render_template('contact.html', 
                         title="Kontak - Portfolio Saya",
                         form=form,
                         year=datetime.now().year)

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html', title="Halaman Tidak Ditemukan"), 404

@app.errorhandler(429)
def too_many_requests(e):
    return render_template('429.html', title="Terlalu Banyak Permintaan"), 429

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html', title="Kesalahan Server"), 500

# Inisialisasi aplikasi
if __name__ == '__main__':
    # Buat folder jika belum ada
    os.makedirs('static/uploads', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    # Inisialisasi database
    database.init_db()
    
    # Jalankan aplikasi
    print("Aplikasi Portfolio berjalan di http://localhost:5000")
    print("Tekan Ctrl+C untuk berhenti")
    
    # Untuk development di Termux Ubuntu
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=True
    )
