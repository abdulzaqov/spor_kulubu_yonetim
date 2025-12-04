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

