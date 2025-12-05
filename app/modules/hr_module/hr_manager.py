from app.core.base_manager import BaseManager
from app.core.data_manager import DataManager
from app.modules.hr_module.staff import Trainer, OfficeStaff, create_staff_from_dict
from app.core.constants import FILE_STAFF

# İnsan Kaynakları süreçlerini yöneten sınıf.
class HRManager(BaseManager):
    
    DATA_FILE = FILE_STAFF
    MAX_STAFF_COUNT = 50

    def __init__(self):
        # Encapsulation için gizli değişken (_ ile başlar)
        self._staff_list = self._load_staff()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def is_salary_valid(salary):
        try:
            return float(salary) >= 17002
        except:
            return False

    @classmethod
    def get_max_staff_limit(cls):
        return cls.MAX_STAFF_COUNT

    # --- ENCAPSULATION (Madde h) ---
    
    @property
    def staff_list(self):
        return self._staff_list

    @staff_list.setter
    def staff_list(self, value):
        if isinstance(value, list):
            self._staff_list = value
        else:
            print("[HATA] Personel listesi geçersiz format.")

    def _load_staff(self):
        raw_data = DataManager.load_data(self.DATA_FILE)
        loaded_list = []
        for item in raw_data:
            try:
