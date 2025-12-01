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
