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
