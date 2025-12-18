import datetime
import time
import re
from typing import List, Dict, Any, Tuple
from app.core.logger import system_logger

# Kullanıcılara (Üye, Personel) bildirim gönderilmesini sağlayan servis.
# Email ve SMS simülasyonu yapar.
class NotificationService:
    
    # Bildirim Tipleri
    TYPE_EMAIL = "EMAIL"
    TYPE_SMS = "SMS"
    
    # Şablonlar
    TEMPLATES = {
        "WELCOME": "Sayın {name}, Spor Kulübümüze hoş geldiniz! Üyeliğiniz: {type}",
        "PAYMENT": "Sayın {name}, {amount} TL tutarındaki ödemeniz alınmıştır.",
        "REMINDER": "Sayın {name}, antrenman programınız hazırlandı. Kontrol etmeyi unutmayın.",
        "WARNING": "Sayın {name}, tesis kurallarına uymadığınız tespit edilmiştir.",
        "MEMBERSHIP_EXPIRING": "Sayın {name}, üyeliğiniz {days} gün içinde sona erecek. Yenilemek için lütfen iletişime geçin.",
        "CLASS_CANCELLED": "Sayın {name}, {class_name} dersi {date} tarihinde iptal edilmiştir.",
        "PROMOTION": "Sayın {name}, özel kampanyamızdan yararlanın! {discount}% indirim fırsatı sizi bekliyor.",
        "BIRTHDAY": "Sayın {name}, doğum gününüz kutlu olsun! Size özel bir hediye hazırladık.",
        "MAINTENANCE": "Sayın {name}, tesisimiz {date} tarihinde bakım nedeniyle kapalı olacaktır.",
        "ACHIEVEMENT": "Sayın {name}, {achievement} başarısını kazandınız! Tebrikler!"
    }

    def __init__(self):
        self._sent_count = 0

    # --- STATIC VE CLASS METOTLAR ---
    @staticmethod
    def validate_contact(contact, type):
        if type == "EMAIL":
            return "@" in contact
        elif type == "SMS":
            return contact.isdigit() and len(contact) >= 10
        return False

    @classmethod
    def get_supported_channels(cls):
        return [cls.TYPE_EMAIL, cls.TYPE_SMS]

    # --- ENCAPSULATION ---
    @property
    def sent_count(self):
        return self._sent_count

    # --- İŞLEVSEL METOTLAR ---

    def send_notification(self, user_name, contact_info, template_key, **kwargs):
        """Genel bildirim gönderme metodu."""
        print(f"\n[BİLDİRİM] Gönderim hazırlanıyor: {user_name}...")
        
        # Şablon kontrolü
        if template_key not in self.TEMPLATES:
            print("[HATA] Geçersiz şablon kodu.")
            return False

        # Mesajı oluştur
        raw_msg = self.TEMPLATES[template_key]
        try:
            # kwargs içindeki verilerle şablonu doldur (örn: name="Ali")
            message = raw_msg.format(name=user_name, **kwargs)
        except KeyError as e:
            print(f"[HATA] Şablon verisi eksik: {e}")
            return False

        # Kanal belirle (Email mi SMS mi?)
        channel = self.TYPE_EMAIL if "@" in contact_info else self.TYPE_SMS

        # Validasyon
        if not self.validate_contact(contact_info, channel):
            print(f"[HATA] İletişim bilgisi geçersiz: {contact_info}")
            return False

        # Simülasyon
        self._simulate_sending(channel, contact_info, message)
        
        return True

    def _simulate_sending(self, channel, contact, message):
        """Ağ gecikmesi ve gönderim simülasyonu."""
        # print(f"  > Kanal: {channel}")
        # print(f"  > Hedef: {contact}")
        # print(f"  > İçerik: {message}")
        
        # Yapay gecikme (Gerçekçilik için)
        time.sleep(0.1)
        
        print(f"  [✓] {channel} gönderildi -> {contact}")
        
        # Logla
        system_logger.log_info(f"{channel} Gönderildi: {contact} | Konu: {message[:30]}...", "NOTIFY")
        
        self._sent_count += 1

    def send_bulk_announcement(self, member_list, message_text):
        """Toplu duyuru gönderimi."""
        print(f"\n--- TOPLU DUYURU: {len(member_list)} Kişi ---")
        count = 0
        for m in member_list:
            # Member nesnesinden veri çek
            # (Dictionary veya Obje olabilir, kontrol et)
            if isinstance(m, dict):
                name = f"{m.get('name')} {m.get('surname')}"
                contact = m.get('email')
            else:
                name = m.get_full_name()
                contact = m.email
            
            if contact:
                self._simulate_sending(self.TYPE_EMAIL, contact, message_text)
                count += 1
        
        print(f"Toplu gönderim tamamlandı: {count}/{len(member_list)} başarılı.")
    
    def send_scheduled_notification(self, user_name, contact_info, template_key, scheduled_time, **kwargs):
        """
        Zamanlanmış bildirim gönderimi (Gelecek özellik için hazırlık).
        
        Args:
            user_name: Kullanıcı adı.
            contact_info: İletişim bilgisi.
            template_key: Şablon anahtarı.
            scheduled_time: Gönderim zamanı (datetime).
            **kwargs: Şablon parametreleri.
            
        Returns:
            bool: Başarılıysa True.
        """
        print(f"\n[ZAMANLANMIŞ BİLDİRİM] {user_name} için {scheduled_time} tarihinde gönderilecek.")
        # Gerçek uygulamada bir zamanlayıcı (scheduler) kullanılabilir
        return True
    
    def get_notification_history(self, limit: int = 10) -> List[Dict]:
        """
        Gönderilen bildirimlerin geçmişini döndürür (Simülasyon).
        
        Args:
            limit: Döndürülecek kayıt sayısı.
            
        Returns:
            List[Dict]: Bildirim geçmişi listesi.
        """
        # Gerçek uygulamada veritabanından çekilir
        return [
            {
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "recipient": "test@example.com",
                "template": "WELCOME",
                "status": "sent"
            }
        ]
    
    def validate_template_parameters(self, template_key: str, provided_params: Dict) -> Tuple[bool, List[str]]:
        """
        Şablon parametrelerinin eksiksiz olup olmadığını kontrol eder.
        
        Args:
            template_key: Şablon anahtarı.
            provided_params: Sağlanan parametreler.
            
        Returns:
            tuple: (Geçerli mi, Eksik parametreler listesi)
        """
        if template_key not in self.TEMPLATES:
            return False, ["Geçersiz şablon anahtarı"]
        
        template = self.TEMPLATES[template_key]
        required_params = re.findall(r'\{(\w+)\}', template)
        missing = [p for p in required_params if p not in provided_params]
        
        return len(missing) == 0, missing
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Bildirim servisi istatistiklerini döndürür.
        
        Returns:
            Dict: İstatistik verileri.
        """
        return {
            "total_sent": self._sent_count,
            "available_templates": len(self.TEMPLATES),
            "supported_channels": self.get_supported_channels()
        }

# Test
if __name__ == "__main__":
    ns = NotificationService()
    ns.send_notification("Ahmet Yılmaz", "ahmet@mail.com", "WELCOME", type="Gold")
    
    # Yeni özellikler testi
    is_valid, missing = ns.validate_template_parameters("WELCOME", {"name": "Test", "type": "Gold"})
    print(f"Şablon geçerliliği: {is_valid}, Eksik: {missing}")
    
    stats = ns.get_statistics()
    print(f"İstatistikler: {stats}")