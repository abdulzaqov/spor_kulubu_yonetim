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
            date_obj: Formatlanacak datetime nesnesi.
            format_string: İstenen format.
            
        Returns:
            str: Formatlanmış tarih string'i.
        """
        try:
            return date_obj.strftime(format_string)
        except (AttributeError, ValueError):
            return ""
    
    @staticmethod
    def calculate_age(birth_year: int) -> int:
        """
        Doğum yılından yaş hesaplar.
        
        Args:
            birth_year: Doğum yılı.
            
        Returns:
            int: Hesaplanan yaş.
        """
        current_year = datetime.datetime.now().year
        age = current_year - birth_year
        return max(0, age)  # Negatif yaş olamaz
    
    @staticmethod
    def is_weekend(date_obj: datetime.datetime) -> bool:
        """
        Tarihin hafta sonu olup olmadığını kontrol eder.
        
        Args:
            date_obj: Kontrol edilecek tarih.
            
        Returns:
            bool: Hafta sonuysa True, değilse False.
        """
        return date_obj.weekday() >= 5  # 5=Cumartesi, 6=Pazar
    
    @staticmethod
    def days_between(start_date: datetime.datetime, end_date: datetime.datetime) -> int:
        """
        İki tarih arasındaki gün sayısını hesaplar.
        
        Args:
            start_date: Başlangıç tarihi.
            end_date: Bitiş tarihi.
            
        Returns:
            int: Gün farkı (mutlak değer).
        """
        try:
            delta = abs(end_date - start_date)
            return delta.days
        except (TypeError, ValueError):
            return 0


class NumberFormatter:
    """
    Sayı formatlama işlemleri için yardımcı sınıf.
    """
    
    @staticmethod
    def format_currency(amount: float, currency: str = "TL") -> str:
        """
        Para birimi formatında sayıyı string'e çevirir.
        
        Args:
            amount: Formatlanacak tutar.
            currency: Para birimi (varsayılan: TL).
            
        Returns:
            str: Formatlanmış para string'i.
        """
        try:
            if currency == "TL":
                return CURRENCY_FMT.format(amount)
            else:
                return f"{amount:,.2f} {currency}"
        except (ValueError, TypeError):
            return "0.00 " + currency
    
    @staticmethod
    def format_percentage(value: float, decimals: int = 2) -> str:
        """
        Yüzde formatında sayıyı string'e çevirir.
        
        Args:
            value: Formatlanacak değer (0-1 arası veya 0-100 arası).
            decimals: Ondalık basamak sayısı.
            
        Returns:
            str: Formatlanmış yüzde string'i.
        """
        try:
            # Eğer 0-1 arasındaysa 100 ile çarp
            if 0 <= value <= 1:
                value = value * 100
            
            return f"{value:.{decimals}f}%"
        except (ValueError, TypeError):
            return "0.00%"
    
    @staticmethod
    def safe_float(value: Any, default: float = 0.0) -> float:
        """
        Güvenli float dönüşümü yapar.
        
        Args:
            value: Dönüştürülecek değer.
            default: Hata durumunda döndürülecek varsayılan değer.
            
        Returns:
            float: Dönüştürülmüş float değeri.
        """
        try:
            return float(value)
        except (ValueError, TypeError):
            return default
    
    @staticmethod
    def safe_int(value: Any, default: int = 0) -> int:
        """
        Güvenli integer dönüşümü yapar.
        
        Args:
            value: Dönüştürülecek değer.
            default: Hata durumunda döndürülecek varsayılan değer.
            
        Returns:
            int: Dönüştürülmüş integer değeri.
        """
        try:
            return int(float(value))  # Önce float'a çevir, sonra int'e
        except (ValueError, TypeError):
            return default


class DataValidator:
    """
    Veri doğrulama işlemleri için yardımcı sınıf.
    """
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Email adresinin geçerliliğini kontrol eder.
        
        Args:
            email: Kontrol edilecek email adresi.
            
        Returns:
            bool: Geçerliyse True, değilse False.
        """
        if not email or len(email) < 5:
            return False
        
        # Basit email regex pattern
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_phone(phone: str, min_length: int = 10, max_length: int = 15) -> bool:
        """
        Telefon numarasının geçerliliğini kontrol eder.
        
        Args:
            phone: Kontrol edilecek telefon numarası.
            min_length: Minimum uzunluk.
            max_length: Maksimum uzunluk.
            
        Returns:
            bool: Geçerliyse True, değilse False.
        """
        if not phone:
            return False
        
        # Sadece rakam kontrolü
        cleaned = re.sub(r'[\s\-\(\)]', '', phone)
        if not cleaned.isdigit():
            return False
        
        return min_length <= len(cleaned) <= max_length
    
    @staticmethod
    def validate_tc_number(tc_no: str) -> bool:
        """
        TC Kimlik Numarası validasyonu (Basit kontrol).
        
        Args:
            tc_no: Kontrol edilecek TC numarası.
            
        Returns:
            bool: Geçerliyse True, değilse False.
        """
        if not tc_no or len(tc_no) != 11:
            return False
        
        if not tc_no.isdigit():
            return False
        
        # İlk hane 0 olamaz
        if tc_no[0] == '0':
            return False
        
        # Basit algoritma kontrolü (İlk 10 hanenin toplamının mod 10'u 11. hane olmalı)
        try:
            first_10_sum = sum(int(tc_no[i]) for i in range(10))
            last_digit = int(tc_no[10])
            return (first_10_sum % 10) == last_digit
        except (ValueError, IndexError):
            return False
    
    @staticmethod
    def validate_range(value: float, min_val: float, max_val: float) -> bool:
        """
        Değerin belirtilen aralıkta olup olmadığını kontrol eder.
        
        Args:
            value: Kontrol edilecek değer.
            min_val: Minimum değer.
            max_val: Maksimum değer.
            
        Returns:
            bool: Aralıktaysa True, değilse False.
        """
        try:
            num_value = float(value)
            return min_val <= num_value <= max_val
        except (ValueError, TypeError):
            return False


class FileHelper:
    """
    Dosya işlemleri için yardımcı metotlar.
    """
    
    @staticmethod
    def get_file_size_mb(file_path: str) -> float:
        """
        Dosya boyutunu megabayt cinsinden döndürür.
        
        Args:
            file_path: Dosya yolu.
            
        Returns:
            float: Dosya boyutu (MB).
        """
        import os
        try:
            size_bytes = os.path.getsize(file_path)
            return size_bytes / (1024 * 1024)  # MB'a çevir
        except (OSError, FileNotFoundError):
            return 0.0
    
    @staticmethod
    def ensure_directory_exists(dir_path: str) -> bool:
        """
        Klasörün var olduğundan emin olur, yoksa oluşturur.
        
        Args:
            dir_path: Klasör yolu.
            
        Returns:
            bool: Başarılıysa True, değilse False.
        """
        import os
        try:
            if not os.path.exists(dir_path):
                os.makedirs(dir_path)
            return True
        except (OSError, PermissionError):
            return False
    
    @staticmethod
    def get_file_extension(filename: str) -> str:
        """
        Dosya uzantısını döndürür.
        
        Args:
            filename: Dosya adı.
            
        Returns:
            str: Dosya uzantısı (nokta dahil).
        """
        if '.' not in filename:
            return ""
        return '.' + filename.split('.')[-1].lower()


# Test fonksiyonları
if __name__ == "__main__":
    # StringValidator testleri
    print("StringValidator Testleri:")
    print(f"Geçerli isim: {StringValidator.is_valid_turkish_name('Ahmet Yılmaz')}")
    print(f"Geçersiz isim: {StringValidator.is_valid_turkish_name('Ahmet123')}")
    
    # DateHelper testleri
    print("\nDateHelper Testleri:")
    today = datetime.datetime.now()
    print(f"Bugünün tarihi: {DateHelper.format_date(today)}")
    print(f"Yaş hesaplama: {DateHelper.calculate_age(1990)}")
    
    # NumberFormatter testleri
    print("\nNumberFormatter Testleri:")
    print(f"Para formatı: {NumberFormatter.format_currency(1234.56)}")
    print(f"Yüzde formatı: {NumberFormatter.format_percentage(0.15)}")
    
    # DataValidator testleri
    print("\nDataValidator Testleri:")
    print(f"Email kontrolü: {DataValidator.validate_email('test@example.com')}")
    print(f"Telefon kontrolü: {DataValidator.validate_phone('5551234567')}")

