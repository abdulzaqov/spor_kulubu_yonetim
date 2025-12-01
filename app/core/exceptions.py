"""
SPOR KULÜBÜ YÖNETİM SİSTEMİ - ÖZEL İSTİSNA SINIFLARI (CUSTOM EXCEPTIONS)

Bu modül, uygulama genelinde fırlatılabilecek tüm özel hata türlerini barındırır.
Standart Python hataları (ValueError, TypeError) yerine bu sınıfların kullanılması,
hata yakalama (Error Handling) süreçlerini daha yönetilebilir ve anlamlı kılar.
"""

class SKYSBaseException(Exception):
    """
    Proje genelindeki tüm özel hataların atası olan temel sınıf.
    Diğer tüm hatalar bu sınıftan türetilir.
    """
    def __init__(self, message="Sistemde beklenmedik bir hata oluştu."):
        self.message = message
        super().__init__(self.message)

# --- ÜYE MODÜLÜ HATALARI ---

class MemberNotFoundException(SKYSBaseException):
    """
    İstenen üye veritabanında bulunamadığında fırlatılır.
    
    Kullanım Yeri: Üye silme, güncelleme veya raporlama işlemleri.
    """
    pass

class InvalidMemberDataException(SKYSBaseException):
    """
    Üye bilgileri (Ad, Soyad, TC vb.) validasyon kurallarına uymadığında fırlatılır.
    
    Örnek: İsimde rakam olması, TC'nin 11 hane olmaması.
    """
    pass

class DuplicateMemberException(SKYSBaseException):
    """
    Zaten kayıtlı olan bir üye (örn: Aynı Email) tekrar eklenmeye çalışıldığında fırlatılır.
    """
    pass

# --- FİNANS MODÜLÜ HATALARI ---

class InsufficientFundsException(SKYSBaseException):
    """
    Gider eklerken kasa bakiyesi yetersizse fırlatılır (Opsiyonel kontrol).
    """
    pass

class InvalidTransactionException(SKYSBaseException):
    """
    Finansal işlem tutarı negatif veya formatı hatalı olduğunda fırlatılır.
    """
    pass

# --- İK MODÜLÜ HATALARI ---

