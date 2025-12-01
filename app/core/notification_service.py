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
