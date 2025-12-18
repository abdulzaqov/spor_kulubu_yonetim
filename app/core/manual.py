"""
KULLANIM KILAVUZU VE SİSTEM DOKÜMANTASYONU

Bu modül, sistemin nasıl kullanılacağını anlatan yardım metinlerini içerir.
UI üzerinden 'Yardım' menüsü seçildiğinde buradaki metinler gösterilir.
"""

def get_user_manual():
    return """
    ================================================================
                    SPOR KULÜBÜ YÖNETİM SİSTEMİ (SKYS)
                            KULLANIM KILAVUZU
    ================================================================

    1. GİRİŞ VE GÜVENLİK
    --------------------
    Sisteme giriş yapmak için yetkili kullanıcı adı ve şifrenizi kullanın.
    Varsayılan yönetici hesabı:
    - Kullanıcı Adı: admin
    - Şifre: admin
    
    Güvenlik nedeniyle ilk girişten sonra şifrenizi 'Hesap Ayarları'
    menüsünden değiştirmeniz önerilir. 3 hatalı giriş denemesi
    hesabın geçici olarak kilitlenmesine neden olur.

    2. ÜYE YÖNETİMİ
    ---------------
    Bu modül üzerinden kulüp üyelerinin kaydını tutabilirsiniz.
    - Yeni Üye Ekle: İsim, soyisim, telefon, boy, kilo bilgilerini girin.
      Sistem otomatik olarak BMI (Vücut Kitle İndeksi) hesaplar.
    - Raporlama: Üyelerin sağlık durumunu analiz eden raporlar alabilirsiniz.
    - Antrenman Programı: Üyenin yaşına ve kilosuna göre otomatik
      bir haftalık program oluşturulur.

    3. İNSAN KAYNAKLARI (İK)
    ------------------------
    Personel maaş ve performans takibi buradan yapılır.
    - Antrenörler: Ders başı prim usulüyle çalışır. Maaş hesaplanırken
      verdiği özel ders sayısı dikkate alınır.
    - Ofis Personeli: Mesai usulü çalışır. Fazla mesai saatleri
      maaşa eklenir.
    
    4. TESİS YÖNETİMİ
    -----------------
    Spor salonundaki sahaların ve ekipmanların durumunu yönetir.
    - Rezervasyon: Bir üyeye belirli bir saat için saha ayırabilirsiniz.
      Sistem çakışmaları (Double Booking) otomatik engeller.
    - Bakım: Ekipmanların bakım zamanı geldiğinde sistem uyarı verir.

    5. FİNANS YÖNETİMİ
    ------------------
    Gelir ve giderlerin takibini sağlar.
    - Bilanço: Anlık olarak kar/zarar durumunu görebilirsiniz.
    - İşlem Güvenliği: Girilen finansal kayıtlar silinebilir ancak
      değiştirilemez (Log tutulur).

    6. SİSTEM YÖNETİMİ
    ------------------
    - Yedekleme: Veritabanını 'backups' klasörüne zipler.
    - Geri Yükleme: Eski bir yedeğe dönebilirsiniz.
    - Loglar: Sistemde yapılan her işlem 'logs' klasöründe tutulur.

    ================================================================
    TEKNİK DESTEK: admin@skys.com | VERSYON: 2.0.0 Enterprise
    ================================================================
    """

def get_developer_notes():
    return """
    GELİŞTİRİCİ NOTLARI
    -------------------
    Bu proje Python kullanılarak, Nesne Yönelimli Programlama (OOP)
    prensiplerine sıkı sıkıya bağlı kalınarak geliştirilmiştir.

    Kullanılan Teknolojiler ve Prensipler:
    1. Inheritance (Kalıtım): BaseManager, Staff, Resource sınıfları.
    2. Encapsulation (Kapsülleme): Tüm değişkenler private/protected.
    3. Polymorphism (Çok Biçimlilik): Maaş hesaplama metodları.
    4. Abstraction (Soyutlama): Abstract Base Classes (ABC).
    5. Singleton Pattern: Logger ve UIManager sınıfları.
    6. Factory Pattern: Nesne oluşturma süreçleri.

    Dosya Yapısı:
    /app
      /core      -> Çekirdek modüller (Auth, UI, Log, Backup)
      /modules   -> İş modülleri (Member, HR, Finance, Facility)
    /data        -> JSON veritabanı dosyaları
    /logs        -> Sistem logları
    
    Kod Standartları:
    - Tüm sınıflar için docstring zorunludur.
    - Public metotlar için type hints kullanılmalıdır.
    - Magic string'ler constants.py'de tanımlanmalıdır.
    - Her modül kendi exception sınıflarını kullanmalıdır.
    
    Test Stratejisi:
    - Unit testler her modül için yazılmalıdır.
    - Integration testler kritik akışlar için gereklidir.
    - Mock objeler test izolasyonu için kullanılmalıdır.
    
    Performans Notları:
    - Büyük veri setleri için lazy loading düşünülmelidir.
    - JSON dosyaları yerine veritabanı geçişi planlanmalıdır.
    - Caching mekanizması sık kullanılan veriler için eklenebilir.
    """
    
def get_api_documentation():
    """
    API dokümantasyonunu döndürür (Gelecek özellik için).
    """
    return """
    API DOKÜMANTASYONU
    ------------------
    Bu bölüm, sistemin REST API endpoint'lerini içerir.
    (Şu anda CLI tabanlı çalışmaktadır, API özelliği gelecek sürümlerde eklenecektir.)
    
    Planlanan Endpoint'ler:
    - GET /api/members - Üye listesi
    - POST /api/members - Yeni üye ekleme
    - GET /api/members/{id} - Üye detayı
    - PUT /api/members/{id} - Üye güncelleme
    - DELETE /api/members/{id} - Üye silme
    
    - GET /api/finance/transactions - İşlem listesi
    - POST /api/finance/transactions - Yeni işlem
    - GET /api/finance/report - Finansal rapor
    
    - GET /api/facility/resources - Tesis listesi
    - POST /api/facility/reservations - Rezervasyon oluşturma
    
    Güvenlik:
    - Tüm endpoint'ler JWT token ile korunacaktır.
    - Rate limiting uygulanacaktır.
    - CORS politikaları yapılandırılacaktır.
    """
    
def get_troubleshooting_guide():
    """
    Sorun giderme kılavuzunu döndürür.
    """
    return """
    SORUN GİDERME KILAVUZU
    ----------------------
    
    1. GİRİŞ YAPAMIYORUM
    - Kullanıcı adı ve şifrenin doğru olduğundan emin olun.
    - Hesap kilitliyse yöneticiye başvurun.
    - Şifre büyük/küçük harf duyarlıdır.
    
    2. VERİLER KAYDEDİLMİYOR
    - 'data' klasörünün yazma izni olduğundan emin olun.
    - Disk alanını kontrol edin.
    - Log dosyalarını inceleyin.
    
    3. REZERVASYON YAPAMIYORUM
    - Sahanın 'Aktif' durumda olduğundan emin olun.
    - Seçilen saatte başka rezervasyon olup olmadığını kontrol edin.
    - Tarih formatının YYYY-MM-DD olduğundan emin olun.
    
    4. RAPOR OLUŞTURULMUYOR
    - 'reports' klasörünün var olduğundan emin olun.
    - Yeterli disk alanı olduğunu kontrol edin.
    - HTML görüntüleyicinizin güncel olduğundan emin olun.
    
    5. YEDEKLEME ÇALIŞMIYOR
    - 'backups' klasörüne yazma izni olduğundan emin olun.
    - Yeterli disk alanı olduğunu kontrol edin.
    - Eski yedekleri temizleyin.
    
    LOG DOSYALARINI İNCELEME:
    - Log dosyaları 'logs' klasöründe bulunur.
    - Format: log_YYYY-MM-DD.txt
    - Hata mesajlarını aramak için 'ERROR' veya 'HATA' kelimelerini kullanın.
    
    DESTEK:
    - Teknik destek: support@skys.com
    - Acil durumlar: +90 XXX XXX XX XX
    """