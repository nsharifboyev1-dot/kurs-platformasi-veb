# app.py

from flask import Flask, render_template, request, redirect, url_for, session, flash
from logic import authenticate_user, create_account 
import os

app = Flask(__name__)
# Maxfiy kalit. RENDER.COM da Xavfsiz bo'lishi uchun muhit o'zgaruvchisi orqali o'rnatish kerak.
app.secret_key = os.environ.get('SECRET_KEY', 'render_uchun_maxfiy_kalitni_kiriting') 

# ===========================================================
# 1. KIRISH SAHIFASI YO'NALISHI
# ===========================================================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = authenticate_user(username, password) 
        
        if user:
            session['logged_in'] = True
            session['username'] = username
            flash(f"Xush kelibsiz, {user['full_name']}!", 'success')
            return redirect(url_for('dashboard')) 
        else:
            flash("Noto'g'ri foydalanuvchi nomi yoki parol.", 'error')
            
    # GET so'rovi yoki POST so'rovi muvaffaqiyatsiz bo'lsa, login sahifasini ko'rsatadi
    return render_template('login.html')

# ===========================================================
# 2. RO'YXATDAN O'TISH SAHIFASI YO'NALISHI
# ===========================================================
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        full_name = request.form.get('full_name')
        
        success, message = create_account(username, password, full_name)
        
        if success:
            flash(message, 'success')
            return redirect(url_for('login'))
        else:
            flash(message, 'error')
            return render_template('signup.html')

    return render_template('signup.html')

# ===========================================================
# 3. ASOSIY DASHBOARD SAHIFASI (Avvalgi customtkinter asosiy oynasi)
# ===========================================================
@app.route('/dashboard')
def dashboard():
    # Foydalanuvchi tizimga kirganligini tekshirish
    if not session.get('logged_in'):
        flash("Tizimga kirish talab etiladi.", 'warning')
        return redirect(url_for('login'))
        
    username = session.get('username')
    # logic.py dan kurslar ma'lumotlarini yuklash mumkin
    # courses = get_all_courses() 
    
    # Endi siz dashboard.html faylini yaratishingiz kerak
    return render_template('dashboard.html', username=username) 

# ===========================================================
# RENDER.COM UCHUN ISHGA TUSHIRISH
# ===========================================================
if __name__ == '__main__':
    # PORT ni muhit o'zgaruvchisidan oladi (Render talab qiladi)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)