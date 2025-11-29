import random
import time
from app.modules.member_module.member_manager import MemberManager
from app.modules.hr_module.hr_manager import HRManager
from app.modules.facility_module.facility_manager import FacilityManager
from app.modules.finance_module.finance_manager import FinanceManager
from app.core.logger import system_logger
from app.core.constants import (
    MEMBERSHIP_GOLD, MEMBERSHIP_SILVER, MEMBERSHIP_BRONZE, MEMBERSHIP_STUDENT,
    CAT_INCOME_DUES, CAT_INCOME_SALES, CAT_EXPENSE_RENT, CAT_EXPENSE_SALARY, CAT_EXPENSE_BILLS
)

# Projenin test verilerini otomatik olarak üreten ve sisteme yükleyen sınıf.
class DataSeeder:
    
    # Seeder ayarlarını tutan sınıf sabiti
    CONFIG = {
        "batch_size": 10,
        "delay": 0.05,
        "verbose": True
    }
    
# Veri Havuzu
    NAMES = [
        "Ahmet", "Mehmet", "Mustafa", "Ali", "Veli", "Hasan", "Hüseyin", "İbrahim", "İsmail", "Osman",
        "Yusuf", "Murat", "Ömer", "Ramazan", "Halil", "Süleyman", "Abdullah", "Mahmut", "Salih", "Recep",
