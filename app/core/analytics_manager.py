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
