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
        data_to_save = [m.to_dict() for m in self.members]
        if DataManager.save_data(self.DATA_FILE, data_to_save):
            return True
        else:
            self.show_error_message("Veriler kaydedilemedi!")
            return False

    def _find_member_obj(self, member_id):
        # ID'ye göre üye bul
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    # --- SOYUT METOTLARIN UYGULANMASI ---

    def add_item(self, **kwargs):
        # Yeni üye ekleme fonksiyonu
        print("\n--- Yeni Üye Kaydı ---")
        
        name = kwargs.get("name")
        surname = kwargs.get("surname")
        phone = kwargs.get("phone")
        email = kwargs.get("email")
        birth_year = kwargs.get("birth_year")
        weight = kwargs.get("weight")
        height = kwargs.get("height")
        m_type = kwargs.get("membership_type")

        if not name or not surname:
            self.show_error_message("Ad ve Soyad alanları zorunludur.")
            return

        new_id = BaseManager.generate_unique_id()
        reg_date = BaseManager.get_current_timestamp_str()

        try:
            new_member = Member(
                member_id=new_id,
                name=name,
                surname=surname,
                phone=phone,
                email=email,
                birth_year=birth_year,
                weight=weight,
                height=height,
                membership_type=m_type
            )
            new_member._registration_date = reg_date

            current_list = self.members
            current_list.append(new_member)
            self.members = current_list 

            if self._save_members_to_file():
                self.show_success_message(f"{MSG_SUCCESS_ADD} ID: {new_id}")

        except ValueError as e:
            self.show_error_message(f"Veri hatası: {e}")
        except Exception as e:
            self.show_error_message(f"Beklenmedik hata: {e}")

    def remove_item(self, item_id):
        # Üye silme - önce onay al
        member = self._find_member_obj(item_id)
        if member:
            print(f"Silinecek Üye: {member.get_full_name()}")
            confirm = input("Onaylıyor musunuz? (E/H): ")
            if confirm.lower() == 'e':
                self.members.remove(member)
                self._save_members_to_file()
                self.show_success_message(MSG_SUCCESS_DELETE)
            else:
                print("İşlem kullanıcı tarafından iptal edildi.")
        else:
            self.show_error_message("Bu ID ile bir üye bulunamadı.")

    def update_item(self, item_id, **kwargs):
        # Üye bilgilerini güncelle
        member = self._find_member_obj(item_id)
        if not member:
            self.show_error_message(ERR_MEMBER_NOT_FOUND)
            return

        print(f"Güncelleme Öncesi: {member.get_full_name()}")
        try:
            if "name" in kwargs and kwargs["name"]: 
                member.name = kwargs["name"]
            
            if "surname" in kwargs and kwargs["surname"]: 
                member.surname = kwargs["surname"]
            
            if "phone" in kwargs and kwargs["phone"]: 
                member.phone = kwargs["phone"]
            
            if "weight" in kwargs and kwargs["weight"]: 
                member.weight = kwargs["weight"]
            
            if "height" in kwargs and kwargs["height"]: 
                member.height = kwargs["height"]
            
            self._save_members_to_file()
            self.show_success_message(MSG_SUCCESS_UPDATE)
        except ValueError as e:
            self.show_error_message(f"Güncelleme hatası: {e}")

    def list_items(self):
        # Tüm üyeleri listele
        if not self.members:
            print("\n[BİLGİ] Henüz kayıtlı üye yok.")
            return

        print(f"\n{'ID':<10} {'AD SOYAD':<25} {'ÜYELİK':<10} {'TELEFON':<15}")
        print("-" * 65)
        for m in self.members:
            print(f"{m.member_id:<10} {m.get_full_name():<25} {m.membership_type:<10} {m.phone:<15}")
        print("-" * 65)
        print(f"Toplam {len(self.members)} üye listelendi.\n")

    # --- ANALİZ VE RAPORLAMA METOTLARI ---

    def generate_health_report(self, member_id):
        # Sağlık raporu oluştur
        member = self._find_member_obj(member_id)
        if not member:
            self.show_error_message(ERR_MEMBER_NOT_FOUND)
            return

        bmi = self._calculate_bmi(member.weight, member.height)
        bmi_status = self._get_bmi_status(bmi)
        ideal_weight = self._calculate_ideal_weight(member.height)
        
        print("\n" + "*"*50)
        print(f"     SAĞLIK RAPORU: {member.get_full_name().upper()}")
        print("*"*50)
        print(f"Yaş              : {member.calculate_age()}")
        print(f"Boy / Kilo       : {member.height}cm / {member.weight}kg")
        print(f"Vücut Kitle İnd. : {bmi:.2f}")
        print(f"Durum            : {bmi_status}")
        print(f"İdeal Kilo Aralığı: {ideal_weight} kg")
        print("-" * 50)
        
        self._print_bmi_advice(bmi_status)
        print("*"*50 + "\n")

    def create_workout_program(self, member_id):
        # Antrenman programı oluştur
        member = self._find_member_obj(member_id)
        if not member:
            self.show_error_message(ERR_MEMBER_NOT_FOUND)
            return

        age = member.calculate_age()
        bmi = self._calculate_bmi(member.weight, member.height)
        
        print(f"\n--- {member.get_full_name()} İÇİN HAFTALIK PROGRAM ---")
        
        program_type = ""
        if age > 50:
            program_type = "Low Impact"
        elif bmi > 30:
            program_type = "Fat Burn"
        elif bmi < 19:
            program_type = "Hypertrophy"
        else:
            program_type = "Athletic"

        print(f"Program Türü: {program_type} (Kişisel Analize Göre)\n")
        
        days = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
        for day in days:
            workout = self._get_daily_workout(day, program_type)
            print(f"> {day:<10}: {workout}")

    # --- STATİK YARDIMCI METOTLAR ---
    
    @staticmethod
    def _calculate_bmi(weight, height):
        # BMI hesapla
        h_meter = height / 100
        return weight / (h_meter ** 2)

    @staticmethod
    def _get_bmi_status(bmi):
        # BMI durumunu belirle
        if bmi < 18.5: return "Zayıf"
        elif 18.5 <= bmi < 24.9: return "Normal"
        elif 25.0 <= bmi < 29.9: return "Fazla Kilolu"
        elif 30.0 <= bmi < 34.9: return "Obez (Tip 1)"
        else: return "Aşırı Obez (Tip 2)"

    @staticmethod
    def _calculate_ideal_weight(height):
        # İdeal kilo aralığını hesapla
        base = height - 100
        min_w = base * 0.9
        max_w = base * 1.1
        return f"{min_w:.1f} - {max_w:.1f}"

    def _print_bmi_advice(self, status):
        # BMI'ye göre tavsiye ver
        if status == "Zayıf":
            print("TAVSİYE: Kalori alımını artırmalısınız.")
            print("- Günde 5-6 öğün beslenin.")
            print("- Karbonhidrat ve protein ağırlıklı diyet uygulayın.")
        elif status == "Normal":
            print("TAVSİYE: Formunuzu korumaya devam edin.")
            print("- Dengeli beslenme ve düzenli uyku.")
            print("- Haftada 3 gün spor.")
        elif status == "Fazla Kilolu":
            print("TAVSİYE: Kalori açığı oluşturmalısınız.")
            print("- Şeker ve hamur işinden uzak durun.")
            print("- Kardiyo antrenmanlarına ağırlık verin.")
        else:
            print("TAVSİYE: Mutlaka profesyonel destek alın.")
            print("- Doktor kontrolünde diyet yapın.")
            print("- Eklemleri zorlamayan yürüyüşler yapın.")

    def _get_daily_workout(self, day, p_type):
        # Günlük antrenman programını döndür
        if day == "Pazar": return "Dinlenme"
        
        if p_type == "Fat Burn":
            return "45dk Tempolu Yürüyüş + 20dk Bisiklet" if day in ["Pazartesi", "Çarşamba", "Cuma"] else "30dk Yüzme"
        elif p_type == "Hypertrophy":
            return "Ağırlık Antrenmanı (Bölgesel)" if day != "Cumartesi" else "Kardiyo"
        else:
            return "Genel Fitness + Esneme"