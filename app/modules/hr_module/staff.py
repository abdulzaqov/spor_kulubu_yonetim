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
