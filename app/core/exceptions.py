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

class StaffNotFoundException(SKYSBaseException):
    """
    İstenen personel ID'si sistemde bulunamadığında fırlatılır.
    """
    pass

class InvalidSalaryException(SKYSBaseException):
    """
    Maaş, asgari ücretin altında girildiğinde veya negatif olduğunda fırlatılır.
    """
    pass

# --- TESİS MODÜLÜ HATALARI ---

class ResourceUnavailableException(SKYSBaseException):
    """
    Bir saha veya ekipman 'Bakımda' veya 'Arızalı' durumundaysa ve
    işlem yapılmak isteniyorsa fırlatılır.
    """
    pass

class ReservationConflictException(SKYSBaseException):
    """
    Seçilen tarih ve saatte saha zaten doluysa fırlatılır.
    Rezervasyon çakışmalarını önlemek için kritiktir.
    """
    pass

# --- GÜVENLİK HATALARI ---

class AuthError(SKYSBaseException):
    """
    Genel kimlik doğrulama hatası.
    """
    pass

class InvalidCredentialsException(AuthError):
    """
    Kullanıcı adı veya şifre hatalı olduğunda fırlatılır.
    """
    pass

class AccountLockedException(AuthError):
    """
    Çok fazla hatalı giriş denemesi sonucu hesap kilitlendiğinde fırlatılır.
    """
    pass

class AccessDeniedException(AuthError):
    """
    Kullanıcının yetkisi olmayan bir alana (örn: Sadece Admin) erişmeye çalıştığında fırlatılır.
    """
    pass

# --- SİSTEM HATALARI ---

class FileOperationException(SKYSBaseException):
    """
    Dosya okuma/yazma işlemleri sırasında (Permission denied vb.) oluşan hatalar.
    """
    pass

class BackupFailedException(SKYSBaseException):
    """
    Yedekleme işlemi başarısız olduğunda fırlatılır.
    """
    pass

# --- VERİ DOĞRULAMA HATALARI ---

class ValidationException(SKYSBaseException):
    """
    Genel veri doğrulama hatası.
    Tüm validasyon hatalarının atasıdır.
    """
    def __init__(self, message="Veri doğrulama hatası.", field_name=None):
        super().__init__(message)
        self.field_name = field_name

class InvalidDateFormatException(ValidationException):
    """
    Tarih formatı hatalı olduğunda fırlatılır.
    """
    def __init__(self, provided_date, expected_format="YYYY-MM-DD"):
        message = f"Tarih formatı hatalı. Girilen: {provided_date}, Beklenen: {expected_format}"
        super().__init__(message, field_name="date")

class InvalidEmailFormatException(ValidationException):
    """
    Email formatı geçersiz olduğunda fırlatılır.
    """
    def __init__(self, email):
        message = f"Geçersiz email formatı: {email}"
        super().__init__(message, field_name="email")

class InvalidPhoneFormatException(ValidationException):
    """
    Telefon numarası formatı geçersiz olduğunda fırlatılır.
    """
    def __init__(self, phone):
        message = f"Geçersiz telefon formatı: {phone}"
        super().__init__(message, field_name="phone")

class ValueOutOfRangeException(ValidationException):
    """
    Değer izin verilen aralığın dışında olduğunda fırlatılır.
    """
    def __init__(self, value, min_val, max_val, field_name="value"):
        message = f"{field_name} değeri ({value}) izin verilen aralık dışında ({min_val}-{max_val})"
        super().__init__(message, field_name=field_name)
        self.value = value
        self.min_value = min_val
        self.max_value = max_val

# --- İŞ MANTIĞI HATALARI ---

class BusinessRuleException(SKYSBaseException):
    """
    İş kuralı ihlali durumunda fırlatılır.
    """
    def __init__(self, message="İş kuralı ihlali.", rule_name=None):
        super().__init__(message)
        self.rule_name = rule_name

class CapacityExceededException(BusinessRuleException):
    """
    Kapasite aşımı durumunda fırlatılır.
    Örnek: Maksimum personel sayısına ulaşıldığında.
    """
    def __init__(self, current_count, max_capacity, entity_type="kayıt"):
        message = f"{entity_type.capitalize()} kapasitesi aşıldı. Mevcut: {current_count}, Maksimum: {max_capacity}"
        super().__init__(message, rule_name="capacity_limit")
        self.current_count = current_count
        self.max_capacity = max_capacity

class TimeConflictException(BusinessRuleException):
    """
    Zaman çakışması durumunda fırlatılır.
    Örnek: Aynı saatte iki rezervasyon yapılmaya çalışıldığında.
    """
    def __init__(self, conflicting_time, entity_name="işlem"):
        message = f"{entity_name.capitalize()} için zaman çakışması: {conflicting_time}"
        super().__init__(message, rule_name="time_conflict")
        self.conflicting_time = conflicting_time

# --- SİSTEM DURUMU HATALARI ---

class SystemMaintenanceException(SKYSBaseException):
    """
    Sistem bakımda olduğunda fırlatılır.
    """
    def __init__(self, maintenance_end_time=None):
        if maintenance_end_time:
            message = f"Sistem bakımda. Tahmini bitiş: {maintenance_end_time}"
        else:
            message = "Sistem şu anda bakımda. Lütfen daha sonra tekrar deneyin."
        super().__init__(message)
        self.maintenance_end_time = maintenance_end_time

class ServiceUnavailableException(SKYSBaseException):
    """
    Servis geçici olarak kullanılamıyorsa fırlatılır.
    """
    def __init__(self, service_name="Servis", retry_after=None):
        message = f"{service_name} şu anda kullanılamıyor."
        if retry_after:
            message += f" Lütfen {retry_after} sonra tekrar deneyin."
        super().__init__(message)
        self.service_name = service_name
        self.retry_after = retry_after