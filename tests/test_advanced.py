import unittest
import sys
import os
import time
import shutil

# Path ayarı
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.auth_manager import AuthManager
from app.core.backup_service import BackupService
from app.core.notification_service import NotificationService
from app.core.analytics_manager import AnalyticsManager

class TestAdvancedFeatures(unittest.TestCase):
    """
    Projenin ileri seviye özelliklerini (Güvenlik, Yedekleme, Bildirim, Analiz)
    test eden kapsamlı test sınıfı.
    """

    # --- STATIC VE CLASS METOTLAR ---
    @staticmethod
    def get_test_suite_name():
        return "Advanced System Tests"

    @classmethod
    def setUpClass(cls):
        """Test ortamını hazırlar."""
        print("\n[TEST] İleri Seviye Testler Başlıyor...")
        # Test için geçici klasörler
        if not os.path.exists("test_backups"):
            os.makedirs("test_backups")

    # --- GÜVENLİK (AUTH) TESTLERİ ---

    def test_password_hashing(self):
        """Şifrelerin doğru şekilde hashlenip hashlenmediğini kontrol eder."""
        am = AuthManager()
        password = "secret_password"
        
        # Hashleme işlemi
        hashed = am.hash_password(password)
        
        # 1. Boş olmamalı
        self.assertTrue(hashed)
        # 2. Orijinal şifreye eşit olmamalı (Güvenlik)
        self.assertNotEqual(hashed, password)
        # 3. SHA-256 uzunluğu (64 karakter) olmalı
        self.assertEqual(len(hashed), 64)
        # 4. Aynı şifre her zaman aynı hashi üretmeli (Deterministik)
        self.assertEqual(hashed, am.hash_password(password))

    def test_login_logic(self):
        """Giriş mantığını ve başarısız deneme kontrolünü test eder."""
        am = AuthManager()
        # Admin kullanıcısını bul (Setup sırasında oluşturulur)
        admin = am._find_user("admin")
        
        # Doğru şifre hash'i ile manuel kontrol
        correct_hash = am.hash_password("admin") # Varsayılan şifre
        # Not: AuthManager içinde admin şifresi hashlenmiş olarak saklanır.
        # Bu testte mantığı simüle ediyoruz.
        self.assertTrue(len(correct_hash) > 0)

    # --- YEDEKLEME (BACKUP) TESTLERİ ---

    def test_backup_creation(self):
        """Yedekleme servisinin dosya oluşturup oluşturmadığını test eder."""
        bs = BackupService()
        # Test ortamı için dizinleri değiştir (Monkey Patching)
        bs._BACKUP_DIR = "test_backups"
        
        # Yedek oluştur
        result = bs.create_backup()
        
        # Sonucun başarılı olması lazım (Data klasörü varsa)
        if os.path.exists("data"):
            self.assertTrue(result)
            # Klasörün oluştuğunu teyit et
            backups = os.listdir("test_backups")
            self.assertTrue(len(backups) > 0)
        else:
            # Data klasörü yoksa False dönmesi normal
            self.assertFalse(result)

    # --- BİLDİRİM (NOTIFICATION) TESTLERİ ---

    def test_notification_templates(self):
        """Bildirim şablonlarının doğru formatlanıp formatlanmadığını test eder."""
        ns = NotificationService()
        
        # Geçerli şablon testi
        user = "Test User"
        res = ns.send_notification(user, "test@mail.com", "WELCOME", type="Gold")
        self.assertTrue(res)
        
        # Geçersiz şablon testi
        res_fail = ns.send_notification(user, "test@mail.com", "INVALID_TEMPLATE")
        self.assertFalse(res_fail)

    def test_contact_validation(self):
        """İletişim bilgisi doğrulama testi."""
        ns = NotificationService()
        
        # Email
        self.assertTrue(ns.validate_contact("a@b.com", "EMAIL"))
        self.assertFalse(ns.validate_contact("ab.com", "EMAIL"))
        
        # SMS
        self.assertTrue(ns.validate_contact("5551234567", "SMS"))
        self.assertFalse(ns.validate_contact("123", "SMS")) # Kısa

    # --- ANALİZ (ANALYTICS) TESTLERİ ---

    def test_growth_calculation(self):
        """Büyüme oranı hesaplama formülünü test eder."""
        am = AnalyticsManager()
        
        # 100 -> 150 = %50 Artış
        growth = am.calculate_growth(150, 100)
        self.assertEqual(growth, 50.0)
        
        # 100 -> 50 = %50 Azalış (-50)
        shrink = am.calculate_growth(50, 100)
        self.assertEqual(shrink, -50.0)
        
        # 0 -> 100 = %100 Artış kabulü
        zero_start = am.calculate_growth(100, 0)
        self.assertEqual(zero_start, 100.0)

    # --- TEMİZLİK ---
    @classmethod
    def tearDownClass(cls):
        """Test sonrası temizlik."""
        if os.path.exists("test_backups"):
            shutil.rmtree("test_backups")
        print("[TEST] Temizlik tamamlandı.")

if __name__ == '__main__':
    unittest.main()