import sys
import os
import time

# Modül yollarını ekle
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

from app.modules.member_module.member_manager import MemberManager
from app.modules.hr_module.hr_manager import HRManager
from app.modules.facility_module.facility_manager import FacilityManager
from app.modules.finance_module.finance_manager import FinanceManager
from app.core.backup_service import BackupService
from app.core.notification_service import NotificationService
from app.core.auth_manager import AuthManager
from app.core.dashboard_manager import DashboardManager
from app.core.ui_manager import ui
from app.core.constants import (
    APP_NAME, APP_VERSION, MENU_MAIN_TITLE, MENU_MEMBER_TITLE, 
    MENU_HR_TITLE, MENU_FACILITY_TITLE, MENU_FINANCE_TITLE, 
    MENU_SYSTEM_TITLE, ROLE_ADMIN, ROLE_USER, MSG_SUCCESS_LOGOUT
)

# Ana uygulama sınıfı
class MainApp:
    
    CONFIG = {
        "debug_mode": True,
        "language": "TR",
        "max_retries": 3
    }

    def __init__(self):
        ui.clear_screen()
        ui.show_loading_bar("Sistem Bileşenleri Yükleniyor", 1.5)
        
        print("[SİSTEM] Modüller yükleniyor...")
        self._auth_manager = AuthManager()
        
        # Giriş kontrolü
        if not self._auth_manager.login():
            print("Giriş başarısız. Sistem kapatılıyor.")
            sys.exit()

        # Modülleri yükle
        ui.show_loading_bar("Veritabanı Bağlantıları Kuruluyor", 1.0)
        self._member_manager = MemberManager()
        self._hr_manager = HRManager()
        self._facility_manager = FacilityManager()
        self._finance_manager = FinanceManager()
        self._backup_service = BackupService()
        self._notification_service = NotificationService()
        self._dashboard_manager = DashboardManager()
        
        ui.print_success("Tüm modüller hazır ve operasyonel.")
        time.sleep(1)

    # --- ENCAPSULATION ---
    
    @property
    def member_manager(self): return self._member_manager
    @property
    def hr_manager(self): return self._hr_manager
    @property
    def facility_manager(self): return self._facility_manager
    @property
    def finance_manager(self): return self._finance_manager

    # --- STATİC VE CLASS METOTLAR ---

    @staticmethod
    def get_app_info():
        return APP_NAME

    @classmethod
    def get_default_config(cls):
        return cls.CONFIG

    # --- MENÜLER ---

    def print_main_menu(self):
        user = self._auth_manager.current_user['username']
        role = self._auth_manager.current_user['role']
        
        ui.print_header(MENU_MAIN_TITLE, f"Kullanıcı: {user} | Rol: {role}")
        
        ui.print_menu_item("1", "Üye İşlemleri (Kayıt, Rapor)")
        ui.print_menu_item("2", "Personel İşlemleri (İK)")
        ui.print_menu_item("3", "Tesis ve Rezervasyon")
        ui.print_menu_item("4", "Finans ve Muhasebe")
        ui.print_menu_item("5", "Sistem Yönetimi & Yedekleme")
        ui.print_menu_item("6", "Hesap Ayarları (Şifre/Kullanıcı)")
        ui.print_menu_item("7", "Yönetici Paneli (Dashboard & Grafikler)")
        print("-" * 40)
        ui.print_menu_item("0", "Güvenli Çıkış")
        print()

    def handle_member_operations(self):
        # Üye işlemleri menüsü
        while True:
            ui.print_header(MENU_MEMBER_TITLE)
            ui.print_menu_item("1", "Yeni Üye Ekle")
