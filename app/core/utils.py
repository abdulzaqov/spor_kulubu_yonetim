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
        
        # Çoklu boşlukları tek boşluğa indir
        cleaned = re.sub(r'\s+', ' ', cleaned)
        
        # Maksimum uzunluk kontrolü
        if len(cleaned) > max_length:
            cleaned = cleaned[:max_length]
        
        return cleaned
    
    @staticmethod
    def extract_numbers(text: str) -> List[int]:
        """
        Metinden sadece sayıları çıkarır.
        
        Args:
            text: İşlenecek metin.
            
        Returns:
            List[int]: Bulunan sayıların listesi.
        """
        numbers = re.findall(r'\d+', text)
        return [int(n) for n in numbers]


class DateHelper:
    """
    Tarih işlemleri için yardımcı metotlar.
    """
    
    @staticmethod
    def parse_date(date_string: str, format_string: str = DATE_FMT) -> Optional[datetime.datetime]:
        """
        String tarihi datetime nesnesine çevirir.
        
        Args:
            date_string: Tarih string'i.
            format_string: Tarih formatı.
            
        Returns:
            datetime.datetime veya None: Başarılıysa datetime, değilse None.
        """
        try:
            return datetime.datetime.strptime(date_string, format_string)
        except (ValueError, TypeError):
            return None
    
    @staticmethod
    def format_date(date_obj: datetime.datetime, format_string: str = DATE_FMT) -> str:
        """
        datetime nesnesini string'e çevirir.
        
        Args:
