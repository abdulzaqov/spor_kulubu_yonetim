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
        return self._id

    @property
    def name(self):
        return self._name.upper()
    
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        print(f"[ENVANTER] Durum değişikliği isteği: {value}")
        if value not in self.VALID_STATUSES:
            print(f"[UYARI] Geçersiz durum '{value}' tespit edildi.")
            print(f"[SİSTEM] Otomatik olarak 'Aktif' atandı.")
            self._status = "Aktif"
        else:
            # Durum değişimi varsa logla
            if hasattr(self, '_status') and self._status != value:
                print(f"[BİLGİ] Durum değişti: {self._status} -> {value}")
                if value == "Arızalı":
                    print("[ACİL] Teknik servis bilgilendirilmeli.")
                elif value == "Bakımda":
                    print("[BİLGİ] Rezervasyonlara kapatıldı.")
