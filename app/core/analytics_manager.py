import datetime
from app.core.base_manager import BaseManager
from app.modules.member_module.member_manager import MemberManager
from app.modules.finance_module.finance_manager import FinanceManager
from app.modules.hr_module.hr_manager import HRManager

class AnalyticsManager(BaseManager):
    """
    Sistemdeki tüm operasyonel verileri (Üye, Finans, İK) analiz ederek
    istatistiksel raporlar ve öngörüler üreten merkezi analiz sınıfı.

    Bu sınıf, ham veriyi işleyerek karar destek mekanizmaları için anlamlı
    bilgiye dönüştürür. Veri madenciliği (Data Mining) prensiplerinin
    basitleştirilmiş bir uygulamasını içerir.

    Attributes:
        _TARGET_MONTHLY_REVENUE (float): Aylık hedeflenen ciro miktarı.
        _GROWTH_TARGET_PERCENT (int): Hedeflenen aylık büyüme yüzdesi.
        _mm (MemberManager): Üye verilerine erişim sağlayan yönetici.
        _fm (FinanceManager): Finans verilerine erişim sağlayan yönetici.
        _hrm (HRManager): İK verilerine erişim sağlayan yönetici.
    """
    
    _TARGET_MONTHLY_REVENUE = 50000.0
    _GROWTH_TARGET_PERCENT = 10

    def __init__(self):
        """
        AnalyticsManager sınıfının başlatıcısı (Constructor).

        Analiz işlemlerinin yapılabilmesi için gerekli olan alt modül yöneticilerini
        (MemberManager, FinanceManager, HRManager) başlatır ve hafızaya alır.
        Bu işlem, 'Dependency Injection' benzeri bir yapıyla modüller arası
        bağımlılığı yönetir.
        """
        self._mm = MemberManager()
        self._fm = FinanceManager()
        self._hrm = HRManager()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def calculate_growth(current, previous):
        """
        İki sayısal değer arasındaki büyüme veya küçülme yüzdesini hesaplar.

        Formül: ((Yeni Değer - Eski Değer) / Eski Değer) * 100

        Bu metot, özellikle finansal tablolarda "Geçen aya göre değişim"
        gibi metrikleri hesaplamak için kullanılır.

        Args:
            current (float): Mevcut (yeni) değer.
            previous (float): Önceki (eski) değer.

        Returns:
            float: Büyüme yüzdesi. Eğer önceki değer 0 ise ve yeni değer pozitifse 100.0 döner.
        """
        if previous == 0:
            return 100.0 if current > 0 else 0.0
        return ((current - previous) / previous) * 100

    @classmethod
    def get_targets(cls):
        """
        İşletmenin genel hedeflerini (KPI - Key Performance Indicators) döndürür.

        Bu hedefler, analiz raporlarında "Gerçekleşen vs Hedeflenen"
        kıyaslaması yapmak için referans alınır.

        Returns:
            dict: Hedefleri içeren sözlük yapısı.
                - revenue: Hedef ciro.
                - growth: Hedef büyüme oranı.
        """
        return {
            "revenue": cls._TARGET_MONTHLY_REVENUE,
            "growth": cls._GROWTH_TARGET_PERCENT
        }

    # --- SOYUT METOTLAR (Interface Uygulaması) ---
    # Bu sınıf bir veri saklama sınıfı olmadığı için (Data Store değil, Processor),
    # CRUD operasyonlarına ihtiyaç duymaz. Ancak BaseManager'dan miras aldığı için
    # bu metotları 'Override' etmek zorundadır.

    def add_item(self, **kwargs):
        """
        Analiz modülünde veri ekleme işlemi yapılmaz.
        Bu metot, soyut sınıf gerekliliğini karşılamak için boş bırakılmıştır.
        """
        pass

    def remove_item(self, item_id):
        """
        Analiz modülünde veri silme işlemi yapılmaz.
        Bu metot, soyut sınıf gerekliliğini karşılamak için boş bırakılmıştır.
        """
        pass

    def update_item(self, item_id, **kwargs):
        """
        Analiz modülünde veri güncelleme işlemi yapılmaz.
        Bu metot, soyut sınıf gerekliliğini karşılamak için boş bırakılmıştır.
        """
        pass
    
    def list_items(self):
        """
        Sistemin genel özet analiz tablosunu konsola basar.
        
        Bu metot, 'get_general_stats' metodunu çağırarak verileri toplar
        ve kullanıcı dostu bir formatta listeler.
        """
        stats = self.get_general_stats()
        print("\n=== GENEL ANALİZ ÖZETİ ===")
        for key, val in stats.items():
            print(f"{key:<25}: {val}")
        print("==========================\n")

    # --- İŞLEVSEL ANALİZ METOTLARI ---

    def get_general_stats(self):
        """
        Sistemin anlık durumuna dair genel sayısal istatistikleri toplar.

        Bu metot şu verileri hesaplar:
        1. Toplam kayıtlı üye sayısı.
        2. Toplam çalışan personel sayısı.
        3. Gerçekleşen toplam finansal işlem adedi.
        4. Toplam Gelir (Income).
        5. Toplam Gider (Expense).
        6. Net Kasa Durumu (Gelir - Gider).

        Returns:
            dict: İstatistik başlıklarını ve değerlerini içeren sözlük.
        """
        total_members = len(self._mm.members)
        total_staff = len(self._hrm.staff_list)
        total_transactions = len(self._fm.transactions)
        
        # Gelir ve Gider hesaplaması (List Comprehension kullanarak)
        income = sum(t.amount for t in self._fm.transactions if t.t_type == "GELİR")
        expense = sum(t.amount for t in self._fm.transactions if t.t_type == "GİDER")
        
        return {
            "Toplam Üye": total_members,
            "Toplam Personel": total_staff,
            "Finansal İşlem Sayısı": total_transactions,
            "Toplam Gelir": f"{income:,.2f} TL",
            "Toplam Gider": f"{expense:,.2f} TL",
            "Net Kasa": f"{(income - expense):,.2f} TL"
        }

    def analyze_member_demographics(self):
        """
        Üye tabanının demografik yapısını (Yaş ve Vücut Tipi) analiz eder.

        Bu analiz, pazarlama stratejileri ve antrenman programı planlaması
        için kritik öneme sahiptir.
        
        Yapılan işlemler:
        1. Her üyenin yaşı hesaplanır ve yaş gruplarına (18-25, 26-35 vb.) ayrılır.
        2. Her üyenin BMI değeri hesaplanır ve sağlık kategorilerine (Normal, Obez vb.) ayrılır.
        3. Tüm üyelerin yaş ortalaması alınır.

        Returns:
            dict: Analiz sonuçlarını içeren yapı.
                - average_age: Ortalama yaş.
                - age_distribution: Yaş grupları dağılımı.
                - bmi_distribution: BMI kategorileri dağılımı.
        """
        members = self._mm.members
        if not members:
            return {}

        # Veri toplama havuzları
        age_groups = {"18-25": 0, "26-35": 0, "36-50": 0, "50+": 0}
        total_age = 0
        
        bmi_counts = {"Zayıf": 0, "Normal": 0, "Fazla Kilolu": 0, "Obez": 0}

        for m in members:
            # Yaş Analizi
            age = m.calculate_age()
            total_age += age
            
            if 18 <= age <= 25: age_groups["18-25"] += 1
            elif 26 <= age <= 35: age_groups["26-35"] += 1
            elif 36 <= age <= 50: age_groups["36-50"] += 1
            else: age_groups["50+"] += 1

            # Vücut Kitle İndeksi (BMI) Analizi
            h_m = m.height / 100
            if h_m > 0:
                bmi = m.weight / (h_m ** 2)
                if bmi < 18.5: bmi_counts["Zayıf"] += 1
                elif bmi < 25: bmi_counts["Normal"] += 1
                elif bmi < 30: bmi_counts["Fazla Kilolu"] += 1
                else: bmi_counts["Obez"] += 1

        avg_age = total_age / len(members) if members else 0
        
        return {
            "average_age": avg_age,
            "age_distribution": age_groups,
            "bmi_distribution": bmi_counts
        }

    def analyze_financial_health(self):
        """
        Şirketin finansal sağlığını kategori bazlı olarak detaylı analiz eder.

        Bu metot, gelir ve giderleri kategorilerine (örn: Aidat, Kira, Fatura)
        göre gruplandırır. Hangi kalemden ne kadar kazanıldığı ve nereye
        ne kadar harcandığı bilgisini çıkarır.

        Algoritma:
        1. Tüm finansal işlemler taranır.
        2. İşlem tipine (GELİR/GİDER) göre ayrılır.
        3. Kategori bazlı toplamlar sözlüklerde (Dictionary) biriktirilir.
        4. En yüksek gelir kaynağı ve en büyük gider kalemi tespit edilir.

        Returns:
            dict: Finansal analiz detayları.
                - income_breakdown: Gelir kategorileri ve tutarları.
                - expense_breakdown: Gider kategorileri ve tutarları.
                - top_income_source: En çok kazandıran kategori.
                - major_expense: En çok harcatan kategori.
        """
        transactions = self._fm.transactions
        
        income_by_category = {}
        expense_by_category = {}
        
        for t in transactions:
            if t.t_type == "GELİR":
                if t.category not in income_by_category:
                    income_by_category[t.category] = 0
                income_by_category[t.category] += t.amount
            else:
                if t.category not in expense_by_category:
                    expense_by_category[t.category] = 0
                expense_by_category[t.category] += t.amount
                
        # Maksimum değerleri bulma (Analitik Zeka)
        top_income = max(income_by_category, key=income_by_category.get) if income_by_category else "Yok"
        top_expense = max(expense_by_category, key=expense_by_category.get) if expense_by_category else "Yok"
        
        return {
            "income_breakdown": income_by_category,
            "expense_breakdown": expense_by_category,
            "top_income_source": top_income,
            "major_expense": top_expense
        }