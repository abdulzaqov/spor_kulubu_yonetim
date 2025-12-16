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
                if input_hash == user_record["password_hash"]:
                    if not user_record["is_active"]:
                        print("[HATA] Bu hesap pasif durumdadır. Yöneticinize başvurun.")
                        return False
                        
                    self._current_user = user_record
                    self._update_last_login(user_record)
                    
                    print(f"\n[BAŞARILI] {MSG_SUCCESS_LOGIN} {username.upper()}!")
                    system_logger.log_info(f"Başarılı giriş: {username}", "AUTH")
                    return True
                else:
                    print(f"[HATA] {MSG_ERR_AUTH_FAILED}")
            else:
                print(f"[HATA] {MSG_ERR_AUTH_FAILED}")
            
            self._login_attempts += 1
            remaining = self.MAX_LOGIN_ATTEMPTS - self._login_attempts
            print(f"[UYARI] Kalan hakkınız: {remaining}")
            system_logger.log_warning(f"Başarısız giriş denemesi: {username}", "AUTH")

        print("\n[BLOKE] Çok fazla hatalı deneme yaptınız. Sistem kilitlendi.")
        system_logger.log_error(f"Sistem girişi bloke edildi: {username}", "AUTH")
        return False

    def logout(self):
        if self._current_user:
            print(f"\n[AUTH] {MSG_SUCCESS_LOGOUT} Güle güle, {self._current_user['username']}!")
            system_logger.log_info(f"Çıkış yapıldı: {self._current_user['username']}", "AUTH")
            self._current_user = None
        else:
            print("[HATA] Zaten oturum açık değil.")

    def register_user(self, admin_username, new_username, new_password, role=ROLE_USER):
        """Yeni kullanıcı oluşturma (Sadece Admin yapabilir)."""
        print(f"\n[AUTH] Yeni kullanıcı kaydı: {new_username}")
        
        # Yetki kontrolü
        if not self._current_user or self._current_user["role"] != ROLE_ADMIN:
            print("[ERİŞİM ENGELİ] Bu işlemi sadece yöneticiler yapabilir.")
            return False

        # Validasyonlar
        if len(new_password) < self.MIN_PASSWORD_LENGTH:
            print(f"[HATA] Şifre en az {self.MIN_PASSWORD_LENGTH} karakter olmalı.")
            return False
        
        if self._find_user(new_username):
            print("[HATA] Bu kullanıcı adı zaten alınmış.")
            return False

        # Kayıt işlemi
        new_user = {
            "username": new_username,
            "password_hash": self.hash_password(new_password),
            "role": role,
            "created_at": datetime.datetime.now().strftime(DATETIME_FMT),
            "last_login": None,
            "is_active": True
        }
        
        self._users.append(new_user)
        self._save_users()
        print(f"[BAŞARILI] Kullanıcı oluşturuldu: {new_username} ({role})")
        system_logger.log_info(f"Yeni kullanıcı oluşturuldu: {new_username} by {self._current_user['username']}", "AUTH")
        return True

    def change_password(self):
        """Şifre değiştirme işlemi."""
        if not self._current_user:
            return

        print("\n--- Şifre Değiştirme ---")
        old_pass = input("Eski Şifre: ")
        
        if self.hash_password(old_pass) != self._current_user["password_hash"]:
            print("[HATA] Eski şifre yanlış.")
            return

        new_pass = input("Yeni Şifre: ")
        confirm_pass = input("Yeni Şifre (Tekrar): ")
        
        if new_pass != confirm_pass:
            print("[HATA] Yeni şifreler eşleşmiyor.")
            return
            
        if len(new_pass) < self.MIN_PASSWORD_LENGTH:
            print(f"[HATA] Şifre çok kısa (Min: {self.MIN_PASSWORD_LENGTH}).")
            return

        # Güncelleme
        self._current_user["password_hash"] = self.hash_password(new_pass)
        
        # Listeyi güncelle (referans üzerinden çalıştığı için _users da güncellenir ama save lazım)
        self._save_users()
        print("[BAŞARILI] Şifreniz güncellendi.")
        system_logger.log_info(f"Şifre değişikliği: {self._current_user['username']}", "AUTH")

    def _find_user(self, username):
        for user in self._users:
            if user["username"] == username:
                return user
        return None

    def _update_last_login(self, user_record):
        user_record["last_login"] = datetime.datetime.now().strftime(DATETIME_FMT)
        self._save_users()

# Test Bloğu
if __name__ == "__main__":
    am = AuthManager()
    # Varsayılan şifre: admin
    am.login()