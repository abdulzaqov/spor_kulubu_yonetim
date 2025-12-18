from abc import ABC, abstractmethod
import datetime
from app.core.constants import ROLE_TRAINER, ROLE_OFFICE, ERR_STAFF_SALARY_NEGATIVE, ERR_STAFF_SALARY_MIN, ERR_STAFF_OVERTIME_LIMIT, DATE_FMT

# Tüm personel sınıflarının atası olan soyut sınıf (Abstract Base Class).
class Staff(ABC):
    
    MINIMUM_WAGE = 17002.0
    
    def __init__(self, staff_id, name, surname, phone, role, base_salary):
        self._staff_id = staff_id
        self._name = name
        self._surname = surname
        self._phone = phone
        self._role = role
        
        # Taban maaş setter'ı tetiklenir
        self.base_salary = base_salary
        
        self._hiring_date = datetime.datetime.now().strftime(DATE_FMT)

    @staticmethod
    def validate_phone_number(phone):
        if len(phone) < 10: return False
        if not phone.isdigit(): return False
        return True

    @classmethod
    def get_company_policy(cls):
        return f"Bu şirkette asgari ücret {cls.MINIMUM_WAGE} TL'dir."

    @property
    def base_salary(self):
        return self._base_salary

    @base_salary.setter
    def base_salary(self, value):
        print(f"[İK] Maaş ataması yapılıyor: {value} TL")
        try:
            val = float(value)
            if val < 0:
                print(f"[HATA] {ERR_STAFF_SALARY_NEGATIVE}")
                raise ValueError(ERR_STAFF_SALARY_NEGATIVE)
            
            if val < self.MINIMUM_WAGE:
                print(f"[UYARI] {ERR_STAFF_SALARY_MIN}")
                print("[SİSTEM] Yasal uyarı: Maaş bordrosu düzeltilmeli.")
            
            self._base_salary = val
            print(f"[BAŞARILI] Personel maaşı onaylandı: {self._base_salary:.2f} TL")
        except ValueError:
            print("[HATA] Maaş formatı sayısal değil.")
            raise ValueError("Maaş sayısal olmalıdır.")

    @property
    def full_name(self):
        return f"{self._name} {self._surname}".upper()

    @property
    def staff_id(self):
        return self._staff_id
    
    @property
    def role(self):
        return self._role

    @abstractmethod
    def calculate_total_salary(self):
        pass

    def to_dict(self):
        return {
            "id": self._staff_id,
            "name": self._name,
            "surname": self._surname,
            "phone": self._phone,
            "role": self._role,
            "base_salary": self._base_salary,
            "hiring_date": self._hiring_date,
            "type": self.__class__.__name__
        }

# Sporcuları eğiten ve özel ders veren antrenör sınıfı.
class Trainer(Staff):
    
    LESSON_BONUS_MULTIPLIER = 1.0

    def __init__(self, staff_id, name, surname, phone, base_salary, private_lesson_count=0):
        super().__init__(staff_id, name, surname, phone, ROLE_TRAINER, base_salary)
        self.private_lesson_count = int(private_lesson_count)
        self.lesson_rate = 500

    @staticmethod
    def is_eligible_for_bonus(lesson_count):
        return lesson_count > 20

    @classmethod
    def get_role_description(cls):
        return "Antrenörler, üyelerin gelişiminden sorumludur ve ders başı prim alırlar."

    @property
    def private_lesson_count(self):
        return self._private_lesson_count

    @private_lesson_count.setter
    def private_lesson_count(self, value):
        print(f"[PERFORMANS] Özel ders sayısı giriliyor: {value}")
        try:
            val = int(value)
            if val < 0:
                print("[HATA] Ders sayısı negatif girildi.")
                return 
            
            if val > 100:
                print(f"[UYARI] {val} ders/ay çok yüksek bir performans. Hata olabilir mi?")
            
            self._private_lesson_count = val
            print("[BAŞARILI] Ders sayısı güncellendi.")
        except ValueError:
            print("[HATA] Ders sayısı tam sayı olmalı.")

    def calculate_total_salary(self):
        bonus = self.private_lesson_count * self.lesson_rate * self.LESSON_BONUS_MULTIPLIER
        total = self._base_salary + bonus
        tax = total * 0.20
        return total - tax

# İdari işleri yürüten ofis personeli sınıfı.
class OfficeStaff(Staff):
    
    OVERTIME_MULTIPLIER = 1.5

    def __init__(self, staff_id, name, surname, phone, base_salary, overtime_hours=0):
        super().__init__(staff_id, name, surname, phone, ROLE_OFFICE, base_salary)
        self.overtime_hours = int(overtime_hours)
        self.overtime_rate = 200

    @staticmethod
    def check_max_overtime(hours):
        return hours <= 50

    @classmethod
    def get_department_info(cls):
        return "Ofis personeli idari işlerden sorumludur."

    @property
    def overtime_hours(self):
        return self._overtime_hours

    @overtime_hours.setter
    def overtime_hours(self, value):
        print(f"[İK] Mesai saati işleniyor: {value}")
        try:
            val = int(value)
            if val < 0:
                print("[HATA] Mesai saati negatif olamaz.")
                return 
            
            if not self.check_max_overtime(val):
                print(f"[YASAL UYARI] {ERR_STAFF_OVERTIME_LIMIT}")
                print("[BİLGİ] Personel dinlendirilmeli.")
            
            self._overtime_hours = val
            print("[BAŞARILI] Mesai çizelgesi güncellendi.")
        except ValueError:
            print("[HATA] Mesai saati tam sayı olmalı.")

    def calculate_total_salary(self):
        overtime_pay = self.overtime_hours * self.overtime_rate * self.OVERTIME_MULTIPLIER
        total = self._base_salary + overtime_pay
        tax = total * 0.15 
        return total - tax

def create_staff_from_dict(data):
    if data["type"] == "Trainer":
        obj = Trainer(data["id"], data["name"], data["surname"], data["phone"], data["base_salary"])
    else:
        obj = OfficeStaff(data["id"], data["name"], data["surname"], data["phone"], data["base_salary"])
    
    if "hiring_date" in data:
        obj._hiring_date = data["hiring_date"]
    return obj