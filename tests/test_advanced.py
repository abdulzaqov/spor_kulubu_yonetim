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

