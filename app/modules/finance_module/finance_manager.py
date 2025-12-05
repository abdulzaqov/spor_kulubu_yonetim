from app.core.base_manager import BaseManager
from app.core.data_manager import DataManager
from app.modules.finance_module.transaction import Transaction
from app.core.constants import (
    FILE_FINANCE, CURRENCY_FMT, MSG_SUCCESS_ADD, MSG_SUCCESS_DELETE,
    ERR_FINANCE_NEGATIVE, ERR_FINANCE_CATEGORY, REPORT_HEADER_FINANCE
)

# Finansal operasyonları yöneten sınıf.
class FinanceManager(BaseManager):
    
    DATA_FILE = FILE_FINANCE
    CURRENCY = "TL"

    def __init__(self):
        # Kapsülleme için _transactions
        self._transactions = self._load_transactions()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def format_currency(amount):
        return CURRENCY_FMT.format(amount)

    @classmethod
    def get_currency_code(cls):
        return cls.CURRENCY

    # --- ENCAPSULATION (Madde h) ---

    @property
    def transactions(self):
        return self._transactions
    
    @transactions.setter
    def transactions(self, value):
        if isinstance(value, list):
            self._transactions = value
        else:
            print("Hatalı veri tipi (Liste bekleniyor).")

    def _load_transactions(self):
        raw_data = DataManager.load_data(self.DATA_FILE)
        t_list = []
        for item in raw_data:
