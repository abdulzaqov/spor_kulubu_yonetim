from app.core.base_manager import BaseManager
from app.core.data_manager import DataManager
from app.modules.facility_module.inventory import SportsCourt, Equipment, create_resource_from_dict
from app.core.constants import (
    FILE_INVENTORY, DATE_FMT, MSG_SUCCESS_ADD, MSG_SUCCESS_DELETE, MSG_SUCCESS_UPDATE,
    ERR_FACILITY_DATE_FORMAT, ERR_FACILITY_CLOSED, ERR_FACILITY_MAINTENANCE, ERR_FACILITY_CONFLICT,
    MSG_ERR_NOT_FOUND, REPORT_HEADER_FACILITY
)
import datetime

# Tesis, envanter ve rezervasyon süreçlerini yöneten sınıf.
class FacilityManager(BaseManager):
    
    DATA_FILE = FILE_INVENTORY
    MAX_RESERVATIONS_PER_DAY = 15

    def __init__(self):
        # Kapsülleme (_resources)
        self._resources = self._load_resources()

    # --- STATIC VE CLASS METOTLAR (Madde e) ---

    @staticmethod
    def validate_date_string(date_text):
        try:
            datetime.datetime.strptime(date_text, DATE_FMT)
            return True
        except ValueError:
            return False

    @classmethod
    def get_rules(cls):
        return "1. Ekipmanlara zarar vermeyin.\n2. Rezervasyon saatlerine uyun."

    # --- ENCAPSULATION (Madde h) ---

    @property
    def resources(self):
        return self._resources

    @resources.setter
    def resources(self, value):
        if isinstance(value, list):
            self._resources = value
        else:
            print("[HATA] Envanter listesi hatalı.")

    def _load_resources(self):
        raw_data = DataManager.load_data(self.DATA_FILE)
        res_list = []
        print("[TESİS] Veriler yükleniyor...")
        for item in raw_data:
            try:
                obj = create_resource_from_dict(item)
                res_list.append(obj)
            except Exception as e:
                print(f"[HATA] Envanter yükleme hatası: {e}")
