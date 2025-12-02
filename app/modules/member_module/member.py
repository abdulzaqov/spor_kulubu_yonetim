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
