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
