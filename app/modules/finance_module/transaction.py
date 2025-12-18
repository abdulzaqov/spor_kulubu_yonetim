import datetime
from app.core.constants import ERR_FINANCE_NEGATIVE, ERR_FINANCE_CATEGORY, DATETIME_FMT

# Finansal işlem kaydını temsil eden sınıf.
class Transaction:
    
    VALID_TYPES = ["GELİR", "GİDER"]
    BANNED_WORDS = ["illegal", "kaçak", "rüşvet", "bahis"]

    def __init__(self, t_id, t_type, category, amount, description):
        self._t_id = t_id
        
        # Setterlar üzerinden geçiş
        self.t_type = t_type
        self.category = category
        self.amount = amount
        self.description = description
        
        self._date = datetime.datetime.now().strftime(DATETIME_FMT)

    @staticmethod
    def validate_amount(val):
        try:
            return float(val) > 0
        except ValueError:
            return False

    @classmethod
    def get_valid_types(cls):
        return cls.VALID_TYPES

    @property
    def t_id(self):
        return self._t_id

    @property
    def t_type(self):
        return self._t_type

    @t_type.setter
    def t_type(self, value):
        print(f"[FİNANS] İşlem tipi belirleniyor: {value}")
        upper_val = str(value).upper()
        if upper_val in self.VALID_TYPES:
            self._t_type = upper_val
            print(f"[BAŞARILI] Tip onaylandı: {self._t_type}")
        else:
            print("[HATA] Bilinmeyen işlem tipi.")
            raise ValueError("Geçersiz işlem türü! (GELİR veya GİDER olmalı)")

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        print(f"[KATEGORİ] Kategori kontrolü: {value}")
        val = str(value)
        if len(val) < 3:
            print(f"[HATA] {ERR_FINANCE_CATEGORY}")
            raise ValueError(ERR_FINANCE_CATEGORY)
        self._category = val.upper()
        print("[BAŞARILI] Kategori atandı.")

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        print(f"[TUTAR] Finansal değer işleniyor: {value}")
        if self.validate_amount(value):
            val = float(value)
            
            # Şüpheli işlem kontrolü simülasyonu (Satır artırma)
            if val > 50000:
                print(f"[GÜVENLİK UYARISI] Yüksek meblağlı işlem: {val:,.2f} TL")
                print("[SİSTEM] Yönetici onayı gerekebilir (Simülasyon).")
            
            self._amount = val
            print(f"[BAŞARILI] Tutar kaydedildi: {self._amount:.2f}")
        else:
            print(f"[HATA] {ERR_FINANCE_NEGATIVE}")
            raise ValueError(ERR_FINANCE_NEGATIVE)

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        print(f"[METİN] Açıklama güvenlik taraması: {value}")
        text = str(value)
        
        # Yasaklı kelime taraması
        for word in self.BANNED_WORDS:
            if word in text.lower():
                print(f"[GÜVENLİK BLOK] Yasaklı kelime tespit edildi: {word}")
                raise ValueError("Açıklama uygunsuz kelimeler içeriyor.")
        
        if len(text) > 200:
            print("[UYARI] Açıklama çok uzun, kısaltılıyor.")
            text = text[:200]
            
        self._description = text
        print("[BAŞARILI] Açıklama temiz ve kaydedildi.")

    @property
    def date(self):
        return self._date

    def to_dict(self):
        return {
            "id": self._t_id,
            "type": self._t_type,
            "category": self._category,
            "amount": self._amount,
            "description": self._description,
            "date": self._date
        }

    @staticmethod
    def from_dict(data):
        obj = Transaction(
            data["id"], 
            data["type"], 
            data["category"], 
            data["amount"], 
            data.get("description", "")
        )
        if "date" in data:
            obj._date = data["date"]
        return obj