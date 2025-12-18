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
        else:
            self.show_error_message("İşlem bulunamadı.")

    def list_items(self):
        print(f"\n{'TARİH':<18} {'TÜR':<8} {'KATEGORİ':<15} {'TUTAR':<12} {'AÇIKLAMA'}")
        print("-" * 75)
        for t in self.transactions:
            sign = "+" if t.t_type == "GELİR" else "-"
            amt_str = f"{t.amount:.2f}"
            print(f"{t.date:<18} {t.t_type:<8} {t.category:<15} {sign}{amt_str:<11} {t.description}")
        print("-" * 75)
        print(f"Toplam Kayıt Sayısı: {len(self.transactions)}")

    def update_item(self, item_id, **kwargs):
        print("[UYARI] Finansal kayıtların güvenliği gereği güncelleme yapılamaz. Kaydı silip yeniden ekleyin.")

    def generate_general_report(self):
        """
        Şirketin genel mali durumunu analiz eden Bilanço Raporunu oluşturur.

        Bu metot, kayıtlı tüm işlemleri tarayarak şunları hesaplar:
        1. Toplam Gelirler (Aidatlar, Satışlar vb.)
        2. Toplam Giderler (Maaşlar, Faturalar vb.)
        3. Net Bakiye (Gelir - Gider)
        4. Kâr/Zarar Durumu

        Ayrıca harcamaların ve gelirlerin kategori bazlı dağılımını (Breakdown)
        çıkararak yöneticinin hangi kaleme ne kadar harcama yapıldığını görmesini sağlar.

        Returns:
            None: Rapor formatlı bir şekilde ekrana basılır.
        """
        
        total_income = 0.0
        total_expense = 0.0
        income_cats = {}
        expense_cats = {}

        for t in self.transactions:
            if t.t_type == "GELİR":
                total_income += t.amount
                income_cats[t.category] = income_cats.get(t.category, 0) + t.amount
            else:
                total_expense += t.amount
                expense_cats[t.category] = expense_cats.get(t.category, 0) + t.amount

        net_balance = total_income - total_expense
        
        print("\n" + "="*50)
        print(f"          {REPORT_HEADER_FINANCE}")
        print("="*50)
        print(f"TOPLAM GELİR   : {self.format_currency(total_income)}")
        print(f"TOPLAM GİDER   : {self.format_currency(total_expense)}")
        print("-" * 50)
        
        status = "KÂRDA" if net_balance >= 0 else "ZARARDA"
        print(f"NET BAKİYE     : {self.format_currency(net_balance)} ({status})")
        print("="*50)
        
        print("\n--- GELİR DAĞILIMI ---")
        for cat, val in income_cats.items():
            print(f" > {cat:<20}: {self.format_currency(val)}")

        print("\n--- GİDER DAĞILIMI ---")
        for cat, val in expense_cats.items():
            print(f" > {cat:<20}: {self.format_currency(val)}")
        print("\n")