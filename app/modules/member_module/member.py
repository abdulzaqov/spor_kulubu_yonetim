import re
import datetime
import time
from app.core.constants import (
    MEMBERSHIP_GOLD, MEMBERSHIP_SILVER, MEMBERSHIP_BRONZE, MEMBERSHIP_STUDENT,
    ERR_MEMBER_NAME_EMPTY, ERR_MEMBER_NAME_TOO_SHORT, ERR_MEMBER_SURNAME_EMPTY,
    ERR_MEMBER_PHONE_DIGIT, ERR_MEMBER_PHONE_LEN, ERR_MEMBER_EMAIL_FORMAT,
    ERR_MEMBER_WEIGHT_RANGE, ERR_MEMBER_HEIGHT_RANGE, DATETIME_FMT
)

# Üye sınıfı
class Member:

    VALID_MEMBERSHIP_TYPES = [MEMBERSHIP_GOLD, MEMBERSHIP_SILVER, MEMBERSHIP_BRONZE, "Standart", MEMBERSHIP_STUDENT]
    DEFAULT_CONTACT_PREF = "Email"

    def __init__(self, member_id, name, surname, phone, email, birth_year, weight, height, membership_type):
        self._member_id = member_id
        
        # Setter'lar validasyon yapar
        self.name = name
        self.surname = surname
        self.phone = phone
        self.email = email
        self.weight = weight
        self.height = height
        self.membership_type = membership_type
        
        self._birth_year = birth_year
        self._registration_date = datetime.datetime.now().strftime(DATETIME_FMT)

    # Static metodlar

    @staticmethod
    def validate_email_format(email_str):
        if not email_str or "@" not in str(email_str) or "." not in str(email_str):
            return False
        if len(email_str) < 5:
            return False
        return True

    @classmethod
    def get_valid_membership_types(cls):
        return cls.VALID_MEMBERSHIP_TYPES

    # Property'ler ve setter'lar

    @property
    def member_id(self):
        return self._member_id

    @property
    def name(self):
        return self._name.capitalize() if self._name else ""

    @name.setter
    def name(self, value):
        print(f"[DEBUG] İsim güncelleniyor... Gelen değer: {value}")
        if not value:
            print(f"[HATA] {ERR_MEMBER_NAME_EMPTY}")
            raise ValueError(ERR_MEMBER_NAME_EMPTY)
        
        clean_val = str(value).strip()
        if len(clean_val) < 2:
            print(f"[HATA] {ERR_MEMBER_NAME_TOO_SHORT}")
            raise ValueError(ERR_MEMBER_NAME_TOO_SHORT)
            
        if any(char.isdigit() for char in clean_val):
             print("[HATA] İsimde rakam tespit edildi.")
             raise ValueError("İsim rakam içeremez.")
        
        self._name = clean_val
        print(f"[BAŞARILI] İsim atandı: {self._name}")

    @property
    def surname(self):
        return self._surname.upper() if self._surname else ""

    @surname.setter
    def surname(self, value):
        print(f"[DEBUG] Soyisim doğrulanıyor... Gelen değer: {value}")
        if not value:
            print(f"[HATA] {ERR_MEMBER_SURNAME_EMPTY}")
            raise ValueError(ERR_MEMBER_SURNAME_EMPTY)
            
        clean_val = str(value).strip()
        if len(clean_val) < 2:
            print(f"[HATA] {ERR_MEMBER_SURNAME_EMPTY}")
            raise ValueError(ERR_MEMBER_SURNAME_EMPTY)
            
        self._surname = clean_val
        print(f"[BAŞARILI] Soyisim güncellendi: {self._surname}")

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        print(f"[SİSTEM] Telefon numarası formatlanıyor: {value}")
        val_str = str(value).replace(" ", "").replace("-", "")
        
        # Sadece rakam kontrolü
        if not val_str.isdigit():
             print(f"[HATA] {ERR_MEMBER_PHONE_DIGIT}")
             raise ValueError(ERR_MEMBER_PHONE_DIGIT)
        
        # Uzunluk kontrolü
        if len(val_str) < 10:
            print(f"[HATA] {ERR_MEMBER_PHONE_LEN}")
            raise ValueError(ERR_MEMBER_PHONE_LEN)
        
        if len(val_str) > 15:
            print("[HATA] Numara çok uzun, uluslararası format hatası olabilir.")
            raise ValueError("Telefon numarası çok uzun.")

        self._phone = val_str
        print("[BAŞARILI] Telefon kaydedildi.")

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        print(f"[KONTROL] Email adresi sorgulanıyor: {value}")
        if not self.validate_email_format(value):
             print(f"[HATA] {ERR_MEMBER_EMAIL_FORMAT}")
             raise ValueError(ERR_MEMBER_EMAIL_FORMAT)
        
        if "example.com" in str(value):
            print("[UYARI] Test domaini (example.com) kullanılıyor.")
            
        self._email = str(value).strip()
        print("[BAŞARILI] Email validasyonu tamamlandı.")

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        # Kilo validasyonu ve analizi
        try:
            val = float(value)
            print(f"[SAĞLIK] Kilo girişi yapıldı: {val} kg")
            
            if val <= 0:
                print("[HATA] Kilo 0 veya negatif olamaz.")
                raise ValueError("Geçersiz kilo değeri.")
            
            if val > 300:
                print(f"[HATA] {ERR_MEMBER_WEIGHT_RANGE}")
                raise ValueError(ERR_MEMBER_WEIGHT_RANGE)
            
            # Eski değerle karşılaştır
            if hasattr(self, '_weight') and self._weight:
                diff = val - self._weight
                if diff > 0:
                    print(f"[ANALİZ] Üye {diff:.1f} kg almış.")
                elif diff < 0:
                    print(f"[ANALİZ] Üye {abs(diff):.1f} kg vermiş.")
                else:
                    print("[ANALİZ] Kilo değişimi yok.")
            
            self._weight = val
            
        except ValueError as e:
            print(f"[EXCEPTION] Kilo veri tipi hatası: {e}")
            raise ValueError("Kilo sayısal bir değer olmalıdır.")

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        print(f"[SAĞLIK] Boy verisi işleniyor: {value} cm")
        try:
            val = float(value)
            if val <= 50:
                print(f"[HATA] {ERR_MEMBER_HEIGHT_RANGE}")
                raise ValueError(ERR_MEMBER_HEIGHT_RANGE)
            if val > 250:
                print(f"[HATA] {ERR_MEMBER_HEIGHT_RANGE}")
                raise ValueError(ERR_MEMBER_HEIGHT_RANGE)
            
            self._height = val
            print("[BAŞARILI] Boy verisi kaydedildi.")
        except ValueError:
            print("[HATA] Boy verisi sayısal değil.")
            raise ValueError("Boy sayısal bir değer olmalıdır.")

    @property
    def membership_type(self):
        return self._membership_type

    @membership_type.setter
    def membership_type(self, value):
        print(f"[ÜYELİK] Üyelik tipi kontrol ediliyor: {value}")
        clean_val = str(value).capitalize()
        
        valid_types = [x.capitalize() for x in self.VALID_MEMBERSHIP_TYPES]
        
        if clean_val not in valid_types:
             print(f"[UYARI] '{clean_val}' standart dışı bir üyelik tipi.")
             print(f"[BİLGİ] Geçerli tipler: {', '.join(valid_types)}")
        
        self._membership_type = value
        print(f"[BAŞARILI] Üyelik tipi ayarlandı: {self._membership_type}")

    @property
    def birth_year(self):
        return self._birth_year

    def get_full_name(self):
        return f"{self.name} {self.surname}"

    def calculate_age(self):
        from datetime import datetime
        current_year = datetime.now().year
        try:
            return current_year - int(self._birth_year)
        except:
            return 0

    def to_dict(self):
        return {
            "id": self._member_id,
            "name": self._name,
            "surname": self._surname,
            "phone": self._phone,
            "email": self._email,
            "birth_year": self._birth_year,
            "weight": self._weight,
            "height": self._height,
            "membership_type": self._membership_type,
            "registration_date": self._registration_date
        }

    @staticmethod
    def from_dict(data):
        obj = Member(
            member_id=data.get("id"),
            name=data.get("name"),
            surname=data.get("surname"),
            phone=data.get("phone"),
            email=data.get("email"),
            birth_year=data.get("birth_year"),
            weight=data.get("weight"),
            height=data.get("height"),
            membership_type=data.get("membership_type")
        )
        if "registration_date" in data:
            obj._registration_date = data["registration_date"]
        return obj
    
    def __str__(self):
        # String temsili
        return (f"Üye Kartı:\n"
                f" - ID: {self.member_id}\n"
                f" - İsim: {self.get_full_name()}\n"
                f" - Tip: {self.membership_type}")

    def __repr__(self):
        # Teknik string temsili
        return (f"<Member(id='{self.member_id}', "
                f"name='{self.name}', "
                f"email='{self.email}')>")