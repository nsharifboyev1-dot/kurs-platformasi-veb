# logic.py

from pathlib import Path
import json
import hashlib

# =========================================================================
# FAYL YO'LLARI (RENDER DA ISHLASH UCHUN MOSLASHTIRILGAN)
# =========================================================================

PROJECT_DIR = Path.cwd() # Veb-serverda joriy papka manzilini oladi

# Sizning fayl nomlaringiz
USERS_FILE = PROJECT_DIR / "users.json"
# Boshqa fayllarni ham shu yerda e'lon qiling:
# CONFIG_FILE = PROJECT_DIR / "courses.json"
# CHATS_FILE = PROJECT_DIR / "chats.json" 

# =========================================================================
# YORDAMCHI FUNKSIYALAR
# =========================================================================

def load_data(file_path, default_value):
    """Fayldan JSON ma'lumotlarni yuklaydi."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # Fayl topilmasa yoki buzilgan bo'lsa, defolt qiymatni qaytarib, saqlab qo'yamiz
        save_data(file_path, default_value)
        return default_value

def save_data(file_path, data):
    """Ma'lumotlarni JSON fayliga saqlaydi."""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        # Fayl bilan bog'liq muammo bo'lsa False qaytaradi
        return False

def hash_password(password):
    """Parolni SHA-256 bilan xashlash."""
    return hashlib.sha256(password.encode()).hexdigest()

# =========================================================================
# ASOSIY MANTIQ (VibeCode2.py DAN KO'CHIRILGAN)
# =========================================================================

# Dastur ishga tushganda foydalanuvchilarni yuklab olamiz
users = load_data(USERS_FILE, {})

def authenticate_user(username, password):
    """Kirish tekshiruvi. Parol xashlanadi va tekshiriladi."""
    global users # Ma'lumotlar yuklanganligiga ishonch hosil qilish
    if not users:
         users = load_data(USERS_FILE, {})
         
    hashed_password = hash_password(password)
    if username in users and users[username]['password'] == hashed_password:
        return users[username] # Muvaffaqiyatli bo'lsa, ma'lumotlarni qaytaradi
    return None

def create_account(username, password, full_name):
    """Yangi foydalanuvchi hisobini yaratish."""
    global users
    if username in users:
        return False, "Bu foydalanuvchi nomi allaqachon mavjud."
    
    new_user = {
        'username': username,
        'password': hash_password(password),
        'full_name': full_name,
        'role': 'student',
    }
    
    users[username] = new_user
    success = save_data(USERS_FILE, users)
    
    if success:
        return True, "Hisob muvaffaqiyatli yaratildi."
    else:
        return False, "Hisob yaratishda fayl xatosi yuz berdi."

# --- Qolgan barcha biznes logikani shu yerga qo'shing (GUI siz) ---
# Masalan: get_all_courses(), save_chat_message(user, message), etc.