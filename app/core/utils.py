"""
YARDIMCI FONKSİYONLAR VE UTİLİTY METOTLARI

Bu modül, proje genelinde kullanılabilecek yardımcı fonksiyonları içerir.
Tekrar eden işlemler için merkezi bir çözüm sağlar.
"""

import re
import datetime
from typing import Optional, List, Dict, Any
from app.core.constants import DATE_FMT, DATETIME_FMT, CURRENCY_FMT


class StringValidator:
    """
    String validasyon işlemlerini yöneten yardımcı sınıf.
    """
    
    @staticmethod
    def is_valid_turkish_name(name: str) -> bool:
        """
        Türkçe isim formatını kontrol eder.
        
        Args:
            name: Kontrol edilecek isim string'i.
            
        Returns:
            bool: Geçerliyse True, değilse False.
        """
        if not name or len(name.strip()) < 2:
            return False
        
        # Türkçe karakterler ve boşluk kontrolü
        pattern = r'^[a-zA-ZçğıöşüÇĞIİÖŞÜ\s]+$'
        return bool(re.match(pattern, name))
    
    @staticmethod
    def sanitize_input(text: str, max_length: int = 255) -> str:
        """
        Kullanıcı girdisini temizler ve güvenli hale getirir.
        
        Args:
            text: Temizlenecek metin.
            max_length: Maksimum uzunluk sınırı.
            
        Returns:
            str: Temizlenmiş metin.
        """
        if not text:
            return ""
        
        # Başta ve sonda boşlukları temizle
        cleaned = text.strip()
