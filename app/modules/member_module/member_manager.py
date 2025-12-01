from app.core.base_manager import BaseManager
from app.core.data_manager import DataManager
from app.modules.member_module.member import Member
from app.core.constants import FILE_MEMBERS, MSG_SUCCESS_ADD, MSG_SUCCESS_DELETE, MSG_SUCCESS_UPDATE, ERR_MEMBER_NOT_FOUND, DATETIME_FMT
import time
from datetime import datetime

# Üye yönetimi için manager sınıfı
class MemberManager(BaseManager):
    """
    Üye işlemlerini yöneten sınıf.
    Üye ekleme, silme, güncelleme ve raporlama işlemlerini yapar.
    """
    
    DATA_FILE = FILE_MEMBERS
    
    BMI_CATEGORIES = {
        "ZAYIF": (0, 18.5),
        "NORMAL": (18.5, 24.9),
        "KİLOLU": (25, 29.9),
        "OBEZ": (30, 999)
    }

    def __init__(self):
        # Üyeleri dosyadan yükle
        self._members = self._load_members_from_file()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def format_member_display(member_obj):
        # Üye bilgisini formatla
        return f"[{member_obj.membership_type}] {member_obj.get_full_name()} ({member_obj.phone})"

    @classmethod
    def get_bmi_category_limits(cls, category_name):
        # BMI kategori limitlerini döndür
        return cls.BMI_CATEGORIES.get(category_name.upper(), (0, 0))

    # --- ENCAPSULATION ---
    
    @property
    def members(self):
        return self._members

    @members.setter
    def members(self, value):
        if isinstance(value, list):
            self._members = value
        else:
            print("[HATA] Üye listesi sadece 'list' veri tipi olabilir.")

    # --- YARDIMCI METOTLAR ---

    def _load_members_from_file(self):
        # Dosyadan üyeleri yükle
        print(f"[DEBUG] {self.DATA_FILE} okunuyor...")
        raw_data = DataManager.load_data(self.DATA_FILE)
        
        member_list = []
        if not raw_data:
            print("[DEBUG] Dosya boş veya okunamadı.")
            return member_list

        for item in raw_data:
            try:
                member_obj = Member.from_dict(item)
                member_list.append(member_obj)
            except Exception as e:
                print(f"[HATA DETAYI] Kayıt atlandı: {e}")
        
        print(f"[DEBUG] Toplam {len(member_list)} üye hafızaya alındı.")
        return member_list

    def _save_members_to_file(self):
        # Üyeleri dosyaya kaydet
