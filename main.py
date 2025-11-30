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
