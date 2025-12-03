import hashlib
import os
import datetime
import time
from app.core.data_manager import DataManager
from app.core.logger import system_logger
from app.core.constants import FILE_USERS, ROLE_ADMIN, ROLE_USER, MENU_AUTH_TITLE, MSG_ERR_AUTH_FAILED, MSG_SUCCESS_LOGIN, MSG_SUCCESS_LOGOUT, DATETIME_FMT

# Kullanıcı kimlik doğrulama, yetkilendirme ve oturum yönetimini sağlayan servis.
# Güvenlik gereği şifreler düz metin olarak değil, SHA-256 ile hashlenerek saklanır.
class AuthManager:
    
    DATA_FILE = FILE_USERS
    MIN_PASSWORD_LENGTH = 6
    MAX_LOGIN_ATTEMPTS = 3
    
    # Varsayılan Admin Hesabı
    DEFAULT_ADMIN = {
        "username": "admin",
        "password_hash": "8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918", # 'admin' şifresinin SHA256 hali
        "role": ROLE_ADMIN,
        "created_at": "2025-01-01 00:00:00",
        "last_login": None,
        "is_active": True
    }

    def __init__(self):
        self._current_user = None
        self._login_attempts = 0
        self._users = self._load_users()
        
        # Eğer hiç kullanıcı yoksa varsayılan admini oluştur
        if not self._users:
            self._create_default_admin()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def hash_password(password):
        """Şifreyi SHA-256 algoritması ile şifreler."""
        if not password:
            return ""
        encoded = password.encode('utf-8')
        return hashlib.sha256(encoded).hexdigest()

    @classmethod
    def get_security_policy(cls):
        return f"Şifreler en az {cls.MIN_PASSWORD_LENGTH} karakter olmalı ve hashlenerek saklanmalıdır."

    # --- ENCAPSULATION ---

    @property
    def current_user(self):
        return self._current_user

    @property
    def is_authenticated(self):
        return self._current_user is not None

    # --- İŞLEVSEL METOTLAR ---

    def _load_users(self):
        """Kullanıcı veritabanını yükler."""
        print("[AUTH] Kullanıcı veritabanı başlatılıyor...")
        data = DataManager.load_data(self.DATA_FILE)
        return data if data else []

    def _save_users(self):
        """Kullanıcı veritabanını kaydeder."""
        DataManager.save_data(self.DATA_FILE, self._users)

    def _create_default_admin(self):
        print("[AUTH] İlk kurulum: Yönetici hesabı oluşturuluyor...")
        self._users.append(self.DEFAULT_ADMIN)
        self._save_users()

    def login(self):
        """
        Kullanıcı oturum açma sürecini yöneten ana metot.

        Güvenlik Protokolleri:
        1. Kullanıcıdan alınan şifre anında SHA-256 algoritması ile hashlenir.
        2. Veritabanındaki kayıtlı hash ile karşılaştırılır (Asla düz metin kıyaslanmaz).
        3. Brute-Force (Kaba Kuvvet) saldırılarını engellemek için her denemede
           yapay bir gecikme (time.sleep) uygulanır.
        4. Maksimum hatalı giriş denemesi (MAX_LOGIN_ATTEMPTS) aşılırsa sistem kilitlenir.

        Returns:
            bool: Giriş başarılıysa True, başarısızsa veya bloke ise False döner.
        """
        
        """Kullanıcı giriş süreci."""
        print("\n" + "="*40)
        print(f"      {MENU_AUTH_TITLE}")
        print("="*40)
        
        while self._login_attempts < self.MAX_LOGIN_ATTEMPTS:
            username = input("Kullanıcı Adı : ").strip()
            password = input("Şifre         : ").strip()
            
            # Boş giriş kontrolü
            if not username or not password:
                print("[HATA] Alanlar boş bırakılamaz.")
                continue

            user_record = self._find_user(username)
            
            # Simüle edilmiş ağ gecikmesi (Güvenlik için brute-force engelleme)
            time.sleep(0.5)
            
            if user_record:
                # Şifre kontrolü
                input_hash = self.hash_password(password)
