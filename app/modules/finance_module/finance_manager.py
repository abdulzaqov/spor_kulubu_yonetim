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
            try:
                t_list.append(Transaction.from_dict(item))
            except Exception as e:
                print(f"[FİNANS] Hatalı kayıt atlandı: {e}")
        return t_list

    def _save_transactions(self):
        data = [t.to_dict() for t in self.transactions]
        DataManager.save_data(self.DATA_FILE, data)

    # --- SOYUT METOTLAR ---

    def add_item(self, **kwargs):
        """
        Sisteme yeni bir finansal işlem (Gelir veya Gider) kaydeder.

        Muhasebe kayıtlarının tutarlılığı için bu metot, Transaction sınıfını kullanarak
        işlem tipini ve tutarı doğrular. Negatif tutar girişleri engellenir.
        Her işlem, benzersiz bir ID ve o anın zaman damgası (Timestamp) ile kayıt altına alınır.

        Args:
            **kwargs: İşlem detayları.
                - type (str): 'GELİR' veya 'GİDER'.
                - category (str): İşlemin kategorisi (Örn: Aidat, Fatura, Maaş).
                - amount (str/float): İşlem tutarı.
                - description (str): İşlemle ilgili kısa açıklama.

        Note:
            Bu metot çalıştırıldığında 'finance.json' dosyası güncellenir ve
            işlem geri alınamaz (ancak 'remove_item' ile silinebilir).
        """
        
        print("\n--- FİNANSAL İŞLEM KAYDI ---")
        t_type = kwargs.get("type")
        cat = kwargs.get("category")
        amount = kwargs.get("amount")
        desc = kwargs.get("description")

        if not cat or not amount:
            self.show_error_message("Kategori ve Tutar alanları zorunludur.")
            return

        new_id = BaseManager.generate_unique_id()

        try:
            new_trans = Transaction(new_id, t_type, cat, amount, desc)
            
            # Listeye property üzerinden erişim
            self.transactions.append(new_trans)
            self._save_transactions()
            
            formatted_amt = self.format_currency(new_trans.amount)
            self.show_success_message(f"{MSG_SUCCESS_ADD} {t_type} işlemi: {formatted_amt}")

        except ValueError as e:
            self.show_error_message(f"Kayıt Hatası: {e}")

    def remove_item(self, item_id):
        found = False
        for t in self.transactions:
            if t.t_id == item_id:
                self.transactions.remove(t)
                found = True
                break
        
        if found:
            self._save_transactions()
            self.show_success_message(MSG_SUCCESS_DELETE)
