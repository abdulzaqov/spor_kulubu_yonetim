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
