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
            self._status = value
        print(f"[BAŞARILI] Yeni durum: {self._status}")

    def to_dict(self):
        return {
            "id": self._id,
            "name": self._name,
            "status": self._status,
            "type": self.__class__.__name__
        }

# Spor Sahası sınıfı (Resource'dan türetildi).
class SportsCourt(Resource):
    
    DEFAULT_OPENING_HOUR = 9
    DEFAULT_CLOSING_HOUR = 22

    def __init__(self, r_id, name, sport_type, price_per_hour):
        super().__init__(r_id, name)
        self._sport_type = sport_type
        
        # Setter tetiklenir
        self.price_per_hour = price_per_hour
        self._reservations = []

    @staticmethod
    def is_hour_valid(hour):
        try:
            h = int(hour)
            return 9 <= h <= 22
        except ValueError:
            return False

    @classmethod
    def get_working_hours(cls):
        return f"{cls.DEFAULT_OPENING_HOUR}:00 - {cls.DEFAULT_CLOSING_HOUR}:00"

    @property
    def sport_type(self):
        return self._sport_type

    @property
    def price_per_hour(self):
        return self._price_per_hour

    @price_per_hour.setter
    def price_per_hour(self, value):
        print(f"[FİYAT] Saha saatlik ücreti güncelleniyor: {value}")
        try:
            val = float(value)
            if val < 0:
                print("[HATA] Fiyat negatif olamaz.")
                raise ValueError("Fiyat negatif olamaz.")
            
            if val > 5000:
                print(f"[UYARI] {val} TL saatlik ücret piyasa ortalamasının çok üzerinde.")
            
            self._price_per_hour = val
            print("[BAŞARILI] Fiyat etiketi güncellendi.")
        except ValueError:
            print("[HATA] Fiyat sayısal olmalıdır.")
            raise

    @property
    def reservations(self):
        return self._reservations

    @reservations.setter
    def reservations(self, value):
        if isinstance(value, list):
            self._reservations = value

    def add_reservation(self, date, hour, member_name):
        self._reservations.append({
            "date": date,
            "hour": hour,
            "member": member_name,
            "timestamp": datetime.datetime.now().strftime(DATETIME_FMT)
        })

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "sport_type": self._sport_type,
            "price_per_hour": self._price_per_hour,
            "reservations": self._reservations
        })
        return data

# Spor Ekipmanı sınıfı (Resource'dan türetildi).
class Equipment(Resource):
    
    MAINTENANCE_PERIOD_DAYS = 30

    def __init__(self, r_id, name, last_maintenance):
        super().__init__(r_id, name)
        self._last_maintenance = last_maintenance

    @staticmethod
    def calculate_days_since(date_str):
        try:
            last = datetime.datetime.strptime(date_str, "%Y-%m-%d")
            diff = datetime.datetime.now() - last
            return diff.days
        except ValueError:
            return 9999

    @classmethod
    def get_maintenance_period(cls):
        return cls.MAINTENANCE_PERIOD_DAYS

    @property
    def last_maintenance(self):
        return self._last_maintenance
    
    @last_maintenance.setter
    def last_maintenance(self, value):
        print(f"[BAKIM] Son bakım tarihi giriliyor: {value}")
        try:
            # Tarih formatı kontrolü
            datetime.datetime.strptime(str(value), DATE_FMT)
            self._last_maintenance = value
            print("[BAŞARILI] Bakım tarihi veritabanına işlendi.")
        except ValueError:
            print("[HATA] Tarih formatı YYYY-AA-GG olmalıdır.")
            # Hata fırlatmıyoruz, eski değer kalsın diye pass geçebiliriz 
            # veya varsayılan atayabiliriz.

    def needs_maintenance(self):
        if self.status in ["Arızalı", "Bakımda"]:
            return True
        days = self.calculate_days_since(self._last_maintenance)
        return days > self.MAINTENANCE_PERIOD_DAYS

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "last_maintenance": self._last_maintenance
        })
        return data

def create_resource_from_dict(data):
    if data["type"] == "SportsCourt":
        obj = SportsCourt(data["id"], data["name"], data.get("sport_type", ""), data.get("price_per_hour", 0))
        if "reservations" in data:
            obj.reservations = data["reservations"]
    else:
        obj = Equipment(data["id"], data["name"], data.get("last_maintenance", ""))
    
    if "status" in data:
        obj.status = data["status"]
    
    return obj