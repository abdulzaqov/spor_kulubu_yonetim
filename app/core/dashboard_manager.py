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
