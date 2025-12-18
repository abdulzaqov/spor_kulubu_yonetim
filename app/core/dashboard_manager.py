import os
import time
from app.core.analytics_manager import AnalyticsManager
from app.core.ui_manager import ui

class DashboardManager:
    """
    Kullanıcıya görsel olarak zenginleştirilmiş bir yönetim paneli (Dashboard) sunan sınıf.

    Bu sınıf, AnalyticsManager'dan aldığı ham istatistiksel verileri işleyerek
    konsol ortamında ASCII karakterleri yardımıyla bar grafikleri ve
    özet tablolar halinde görselleştirir.

    Attributes:
        BAR_CHAR (str): Grafikte dolu kısımları temsil eden karakter.
        EMPTY_CHAR (str): Grafikte boş kısımları temsil eden karakter.
        _analytics (AnalyticsManager): Veri analizi sağlayan yönetici nesnesi.
    """
    
    BAR_CHAR = "█"
    EMPTY_CHAR = "░"
    
    def __init__(self):
        """
        DashboardManager başlatıcısı.
        Gerekli olan AnalyticsManager örneğini oluşturur.
        """
        self._analytics = AnalyticsManager()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def normalize_value(value, max_val, scale=20):
        """
        Verilen sayısal değeri, grafik genişliğine göre normalize eder (ölçekler).

        Örnek:
        Eğer maksimum değer 100 ise ve grafiğimiz 20 birim genişliğindeyse:
        - 50 değeri -> 10 birimlik çubuğa dönüşür.
        - 100 değeri -> 20 birimlik çubuğa dönüşür.

        Args:
            value (float): Çizilecek değer.
            max_val (float): Veri setindeki en büyük değer (Referans).
            scale (int): Grafiğin toplam karakter genişliği.

        Returns:
            int: Çizilecek karakter sayısı.
        """
        if max_val == 0: return 0
        return int((value / max_val) * scale)

    @classmethod
    def get_graph_chars(cls):
        """
        Grafik çiziminde kullanılan karakter setini döndürür.
        
        Returns:
            tuple: (Dolu Karakter, Boş Karakter)
        """
        return cls.BAR_CHAR, cls.EMPTY_CHAR

    # --- ENCAPSULATION ---
    
    @property
    def analytics(self):
        """AnalyticsManager nesnesine erişim sağlayan property."""
        return self._analytics

    # --- GRAFİK ÇİZİM METOTLARI ---

    def draw_bar_chart(self, title, data_dict, color="BLUE"):
        """
        Verilen sözlük (Dictionary) verisini konsolda yatay bar grafiği olarak çizer.

        Bu metot, veri görselleştirme tekniklerini kullanarak kullanıcıların
        verileri sayısal olarak değil, oransal olarak algılamasını kolaylaştırır.
        
        İşleyiş:
        1. Veri setindeki maksimum değer bulunur.
        2. Etiketlerin (Labels) hizalanması için maksimum uzunluk hesaplanır.
        3. Her bir veri kalemi için 'normalize_value' metodu ile çubuk uzunluğu belirlenir.
        4. Renk kodları ve ASCII karakterleri birleştirilerek satır satır çizim yapılır.
        5. Görsellik için her satır arasına milisaniyelik gecikme (animasyon) eklenir.

        Args:
            title (str): Grafiğin başlığı.
            data_dict (dict): Çizilecek veriler (Örn: {"Pazartesi": 100}).
            color (str): Çubukların rengi ('BLUE', 'GREEN', 'RED').
        """
        if not data_dict:
            print(f"\n[GRAFİK] {title} için veri yok.")
            return

        print(f"\n{ui.BOLD}📊 {title.upper()} 📊{ui.ENDC}")
        print("-" * 50)
        
        # Ölçekleme referansı
        max_val = max(data_dict.values())
        # Hizalama referansı
        max_label_len = max([len(str(k)) for k in data_dict.keys()])
        
        graph_width = 40
        
        for label, value in data_dict.items():
            # Çubuk uzunluğunu hesapla
            bar_len = self.normalize_value(value, max_val, graph_width)
            
            # Renk seçimi (UI Manager sabitlerini kullanır)
            bar_color = ui.OKBLUE if color == "BLUE" else ui.OKGREEN
            if color == "RED": bar_color = ui.FAIL
            
            # Çubuğu oluştur
            bar_str = bar_color + (self.BAR_CHAR * bar_len) + ui.ENDC
            
            # Formatlı yazdırma (Alignment)
            # Yapı: Etiket (Sola dayalı) | Grafik Çubuğu (Renkli) (Sayısal Değer)
            print(f"{label:<{max_label_len}} | {bar_str} ({value})")
            
            # Animasyon efekti
            time.sleep(0.05)
            
        print("-" * 50 + "\n")

    def show_main_dashboard(self):
        """
        Yönetici ana kontrol panelini (Dashboard) oluşturur ve görüntüler.

        Bu metot, sistemdeki tüm önemli metrikleri tek bir ekranda toplar.
        Sırasıyla şu bileşenleri çizer:
        1. Sayısal Özet Panosu (Toplam Üye, Ciro vb.)
        2. Üye Demografisi Grafikleri (Yaş ve BMI Dağılımı)
        3. Finansal Durum Grafikleri (Gelir/Gider Dağılımı)

        Kullanıcı arayüzünü temizlemek için önce ekranı siler.
        """
        ui.clear_screen()
        ui.print_header("YÖNETİCİ KONTROL PANELİ (DASHBOARD)")
        
        # 1. Genel İstatistikler Tablosu
        stats = self.analytics.get_general_stats()
        print(f"{ui.OKCYAN}--- GENEL DURUM ---{ui.ENDC}")
        for k, v in stats.items():
            print(f" > {k:<25}: {ui.BOLD}{v}{ui.ENDC}")
        print()
        
        # 2. Üye Demografisi (Grafiksel Gösterim)
        demographics = self.analytics.analyze_member_demographics()
        if demographics:
            # Yaş Dağılımı (Mavi Grafik)
            self.draw_bar_chart("Üye Yaş Dağılımı", demographics["age_distribution"], "BLUE")
            # BMI Dağılımı (Kırmızı Grafik - Sağlık verisi olduğu için dikkat çekici)
            self.draw_bar_chart("Vücut Kitle İndeksi (BMI)", demographics["bmi_distribution"], "RED")
        
        # 3. Finansal Durum (Grafiksel Gösterim)
        financials = self.analytics.analyze_financial_health()
        if financials:
            # Gelirler (Yeşil - Pozitif)
            self.draw_bar_chart("Gelir Kaynakları", financials["income_breakdown"], "GREEN")
            # Giderler (Kırmızı - Negatif)
            self.draw_bar_chart("Gider Kalemleri", financials["expense_breakdown"], "RED")
            
        input(f"\n{ui.WARNING}Ana menüye dönmek için Enter'a basın...{ui.ENDC}")

if __name__ == "__main__":
    db = DashboardManager()
    test_data = {"Ocak": 100, "Şubat": 150, "Mart": 120, "Nisan": 200}
    db.draw_bar_chart("Aylık Satışlar (Test)", test_data)