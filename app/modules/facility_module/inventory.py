import datetime
from app.core.constants import DATE_FMT, DATETIME_FMT

# Tesis içindeki tüm fiziksel varlıkların (Saha, Ekipman vb.) atası olan sınıf.
class Resource:
    
    VALID_STATUSES = ["Aktif", "Bakımda", "Arızalı", "Pasif"]

    def __init__(self, r_id, name, status="Aktif"):
        self._id = r_id
        if len(name) < 2:
            raise ValueError("Varlık ismi çok kısa.")
        self._name = name
        self.status = status 

    @staticmethod
    def validate_id_format(r_id):
        if not r_id or not isinstance(r_id, str): return False
        return True

    @classmethod
    def get_available_statuses(cls):
        return cls.VALID_STATUSES

    @property
    def resource_id(self):
