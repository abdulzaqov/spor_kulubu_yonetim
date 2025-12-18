"""
SABİT DEĞERLER VE METİN HAVUZU (CONSTANTS)

Bu modül, uygulama genelinde kullanılan tüm sabit metinleri,
hata mesajlarını, menü başlıklarını ve ayar değerlerini içerir.
Kod içinde "Magic String" kullanımını önlemek için oluşturulmuştur.
"""

# --- SİSTEM AYARLARI ---
APP_NAME = "SKYS - Spor Kulübü Yönetim Sistemi"
APP_VERSION = "2.0.0 (Enterprise Edition)"
DEFAULT_LANGUAGE = "TR"
DEBUG_MODE = True
LOG_DIR = "logs"
BACKUP_DIR = "backups"
REPORT_DIR = "reports"

# --- DOSYA İSİMLERİ ---
FILE_MEMBERS = "members.json"
FILE_STAFF = "staff.json"
FILE_FINANCE = "finance.json"
FILE_INVENTORY = "inventory.json"
FILE_USERS = "users.json"

# --- MENÜ BAŞLIKLARI ---
MENU_MAIN_TITLE = "ANA MENÜ"
MENU_MEMBER_TITLE = "ÜYE YÖNETİM PANELİ"
MENU_HR_TITLE = "İK VE PERSONEL YÖNETİMİ"
MENU_FACILITY_TITLE = "TESİS VE REZERVASYON"
MENU_FINANCE_TITLE = "FİNANS VE MUHASEBE"
MENU_SYSTEM_TITLE = "SİSTEM YÖNETİMİ"
MENU_AUTH_TITLE = "GÜVENLİ GİRİŞ EKRANI"

# --- KULLANICI MESAJLARI (BAŞARILI) ---
MSG_SUCCESS_ADD = "Kayıt başarıyla eklendi."
MSG_SUCCESS_UPDATE = "Güncelleme işlemi başarılı."
MSG_SUCCESS_DELETE = "Kayıt sistemden silindi."
MSG_SUCCESS_LOGIN = "Sisteme hoşgeldiniz."
MSG_SUCCESS_LOGOUT = "Oturum güvenli bir şekilde kapatıldı."
MSG_SUCCESS_BACKUP = "Sistem yedeği başarıyla alındı."
MSG_SUCCESS_RESTORE = "Sistem yedeği geri yüklendi."

# --- KULLANICI MESAJLARI (HATA) ---
MSG_ERR_NOT_FOUND = "Aradığınız kayıt bulunamadı."
MSG_ERR_INVALID_INPUT = "Hatalı veya eksik veri girişi yaptınız."
MSG_ERR_AUTH_FAILED = "Kullanıcı adı veya şifre hatalı."
MSG_ERR_PERMISSION = "Bu işlem için yetkiniz bulunmamaktadır."
MSG_ERR_FILE_READ = "Veri dosyası okunamadı veya bozuk."
MSG_ERR_FILE_WRITE = "Veriler diske yazılamadı."
MSG_ERR_CONFLICT = "Çakışma tespit edildi (Örn: Dolu rezervasyon)."

# --- ÜYELİK TİPLERİ ---
MEMBERSHIP_GOLD = "Gold"
MEMBERSHIP_SILVER = "Silver"
MEMBERSHIP_BRONZE = "Bronze"
MEMBERSHIP_STUDENT = "Öğrenci"

# --- PERSONEL ROLLERİ ---
ROLE_ADMIN = "ADMIN"
ROLE_USER = "USER"
ROLE_TRAINER = "Antrenör"
ROLE_OFFICE = "Ofis Personeli"

# --- FİNANS KATEGORİLERİ ---
CAT_INCOME_DUES = "Aidat"
CAT_INCOME_SALES = "Ürün Satışı"
CAT_EXPENSE_RENT = "Kira"
CAT_EXPENSE_SALARY = "Maaş Ödemesi"
CAT_EXPENSE_BILLS = "Faturalar"

# --- LOG MESAJLARI ---
LOG_SYS_START = "Sistem başlatıldı."
LOG_SYS_STOP = "Sistem kapatıldı."
LOG_AUTH_LOGIN = "Kullanıcı girişi: {}"
LOG_AUTH_FAIL = "Başarısız giriş denemesi: {}"
LOG_DATA_ADD = "Yeni veri eklendi: {}"
LOG_DATA_DEL = "Veri silindi: {}"

# --- FORMATLAR ---
DATE_FMT = "%Y-%m-%d"
DATETIME_FMT = "%Y-%m-%d %H:%M:%S"
CURRENCY_FMT = "{:,.2f} TL"

# --- UI RENKLERİ VE SEMBOLLER ---
UI_BORDER_H = "═"
UI_BORDER_V = "║"
UI_CORNER_TL = "╔"
UI_CORNER_TR = "╗"
UI_CORNER_BL = "╚"
UI_CORNER_BR = "╝"
UI_ICON_SUCCESS = "[✓]"
UI_ICON_ERROR = "[!]"
UI_ICON_WARNING = "[?]"

ERR_MEMBER_NAME_EMPTY = "Üye adı alanı boş bırakılamaz. Lütfen geçerli bir isim giriniz."
ERR_MEMBER_NAME_TOO_SHORT = "Girilen isim çok kısa. En az 2 karakter olmalıdır."
ERR_MEMBER_SURNAME_EMPTY = "Soyisim alanı zorunludur."
ERR_MEMBER_PHONE_DIGIT = "Telefon numarası sadece rakamlardan oluşmalıdır."
ERR_MEMBER_PHONE_LEN = "Telefon numarası eksik veya hatalı (10 hane kuralı)."
ERR_MEMBER_EMAIL_FORMAT = "Girilen e-posta adresi geçerli formatta değil (örn: ornek@mail.com)."
ERR_MEMBER_WEIGHT_RANGE = "Kilo değeri mantıksal sınırlar (0-300 kg) dışında."
ERR_MEMBER_HEIGHT_RANGE = "Boy değeri mantıksal sınırlar (50-250 cm) dışında."
ERR_MEMBER_NOT_FOUND = "Sistemde bu ID numarasına sahip bir üye kaydı bulunamadı."

ERR_STAFF_SALARY_NEGATIVE = "Maaş girişi negatif olamaz."
ERR_STAFF_SALARY_MIN = "Girilen maaş yasal asgari ücret sınırının altındadır."
ERR_STAFF_OVERTIME_LIMIT = "Yasal mesai sınırı aşıldı. Personel dinlendirilmeli."

ERR_FACILITY_DATE_FORMAT = "Tarih formatı hatalı. Beklenen format: YYYY-AA-GG."
ERR_FACILITY_CLOSED = "Tesisimiz belirtilen saatlerde hizmet vermemektedir."
ERR_FACILITY_MAINTENANCE = "Seçilen saha şu anda bakımda olduğu için işlem yapılamaz."
ERR_FACILITY_CONFLICT = "Seçilen saatte saha dolu. Lütfen başka bir saat seçiniz."

ERR_FINANCE_NEGATIVE = "Finansal işlem tutarı pozitif olmalıdır."
ERR_FINANCE_CATEGORY = "Kategori ismi çok kısa veya geçersiz."

# --- UI ETİKETLERİ ---
LABEL_ID = "Kayıt Numarası (ID)"
LABEL_NAME = "Adı"
LABEL_SURNAME = "Soyadı"
LABEL_PHONE = "Telefon No"
LABEL_EMAIL = "E-Posta Adresi"
LABEL_STATUS = "Güncel Durum"
LABEL_DATE = "İşlem Tarihi"
LABEL_AMOUNT = "Tutar (TL)"

# --- RAPOR BAŞLIKLARI ---
REPORT_HEADER_MEMBER = "ÜYE LİSTESİ VE DURUM RAPORU"
REPORT_HEADER_FINANCE = "GENEL MALİ DURUM VE BİLANÇO"
REPORT_HEADER_FACILITY = "TESİS ENVANTER VE REZERVASYON DURUMU"
REPORT_HEADER_HR = "PERSONEL MAAŞ VE PERFORMANS RAPORU"