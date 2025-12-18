import random
import time
from app.modules.member_module.member_manager import MemberManager
from app.modules.hr_module.hr_manager import HRManager
from app.modules.facility_module.facility_manager import FacilityManager
from app.modules.finance_module.finance_manager import FinanceManager
from app.core.logger import system_logger
from app.core.constants import (
    MEMBERSHIP_GOLD, MEMBERSHIP_SILVER, MEMBERSHIP_BRONZE, MEMBERSHIP_STUDENT,
    CAT_INCOME_DUES, CAT_INCOME_SALES, CAT_EXPENSE_RENT, CAT_EXPENSE_SALARY, CAT_EXPENSE_BILLS
)

# Projenin test verilerini otomatik olarak üreten ve sisteme yükleyen sınıf.
class DataSeeder:
    
    # Seeder ayarlarını tutan sınıf sabiti
    CONFIG = {
        "batch_size": 10,
        "delay": 0.05,
        "verbose": True
    }
    
# Veri Havuzu
    NAMES = [
        "Ahmet", "Mehmet", "Mustafa", "Ali", "Veli", "Hasan", "Hüseyin", "İbrahim", "İsmail", "Osman",
        "Yusuf", "Murat", "Ömer", "Ramazan", "Halil", "Süleyman", "Abdullah", "Mahmut", "Salih", "Recep",
        "Fatih", "Kadir", "Emre", "Hakan", "Adem", "Kemal", "Yaşar", "Bekir", "Musa", "Metin",
        "Ayşe", "Fatma", "Emine", "Hatice", "Zeynep", "Elif", "Meryem", "Şerife", "Zehra", "Sultan",
        "Hanife", "Merve", "Havva", "Zeliha", "Esra", "Fadime", "Özlem", "Hacer", "Yasemin", "Hülya",
        "Sema", "Sevim", "Gülten", "Nesrin", "Aysel", "Leyla", "Derya", "Filiz", "Aslı", "Dilek",
        "Caner", "Taner", "Soner", "Zafer", "Muzaffer", "Cevdet", "Necdet", "Hikmet", "Fikret", "Servet"
    ]
    
    SURNAMES = [
        "Yılmaz", "Kaya", "Demir", "Çelik", "Şahin", "Yıldız", "Yıldırım", "Öztürk", "Aydın", "Özdemir",
        "Arslan", "Doğan", "Kılıç", "Aslan", "Çetin", "Kara", "Koç", "Kurt", "Özkan", "Şimşek",
        "Polat", "Özcan", "Korkmaz", "Çakır", "Erdoğan", "Yavuz", "Can", "Acar", "Şen", "Aktaş",
        "Güler", "Yalçın", "Güneş", "Bozkurt", "Bulut", "Keskin", "Ünal", "Turan", "Gül", "Özer",
        "Işık", "Kaplan", "Avcı", "Sarı", "Tekin", "Taş", "Köse", "Yüksel", "Ateş", "Aksoy"
    ]

    MEMBERSHIPS = [MEMBERSHIP_GOLD, MEMBERSHIP_SILVER, MEMBERSHIP_BRONZE, "Platin", MEMBERSHIP_STUDENT]

    def __init__(self):
        print("--- VERİ ÜRETİM MOTORU (SEEDER) BAŞLATILIYOR ---")
        # Encapsulation için gizli değişkenler
        self._member_mgr = MemberManager()
        self._hr_mgr = HRManager()
        self._facility_mgr = FacilityManager()
        self._finance_mgr = FinanceManager()
        self._generated_count = 0

    # --- STATİC VE CLASS METOTLAR ---

    @staticmethod
    def generate_random_phone():
        # Rastgele ve geçerli bir telefon numarası üretir
        prefix = random.choice(["532", "533", "542", "543", "555", "505"])
        number = random.randint(1000000, 9999999)
        return f"{prefix}{number}"

    @classmethod
    def get_seeder_version(cls):
        return "1.0.0"

    # --- ENCAPSULATION ---

    @property
    def generated_count(self):
        return self._generated_count

    @generated_count.setter
    def generated_count(self, value):
        if value < 0:
            print("Sayaç negatif olamaz.")
        else:
            self._generated_count = value

    # --- SEEDING METOTLARI ---

    def seed_members(self, count=50):
        print(f"\n[SEEDER] {count} adet üye profili oluşturuluyor...")
        success = 0
        for i in range(count):
            name = random.choice(self.NAMES)
            surname = random.choice(self.SURNAMES)
            phone = self.generate_random_phone()
            email = f"{name.lower()}.{surname.lower()}{random.randint(1,999)}@testmail.com"
            byear = str(random.randint(1970, 2005))
            weight = str(random.randint(50, 110))
            height = str(random.randint(160, 200))
            mtype = random.choice(self.MEMBERSHIPS)
            
            try:
                # Yönetici sınıfını kullanarak ekle
                self._member_mgr.add_item(
                    name=name, surname=surname, phone=phone, email=email,
                    birth_year=byear, weight=weight, height=height, membership_type=mtype
                )
                success += 1
                self.generated_count += 1
            except Exception as e:
                # Hata olsa bile devam et (Test amaçlı)
                pass
            
            # Sistem yükünü simüle et
            if self.CONFIG["verbose"] and i % 10 == 0:
                print(f"  -> {i}/{count} üye işlendi...")
                
        print(f"[SEEDER] {success} üye başarıyla veritabanına eklendi.")

    def seed_staff(self, count=20):
        print(f"\n[SEEDER] {count} adet personel işe alım simülasyonu...")
        for i in range(count):
            name = random.choice(self.NAMES)
            surname = random.choice(self.SURNAMES)
            phone = self.generate_random_phone()
            # Asgari ücret üstünde rastgele maaş
            salary = str(random.randint(17002, 45000))
            type_choice = random.choice(["1", "2"]) 
            
            try:
                self._hr_mgr.add_item(
                    name=name, surname=surname, phone=phone, 
                    salary=salary, type=type_choice
                )
                self.generated_count += 1
            except Exception:
                pass
        print(f"[SEEDER] İK modülü verileri tamamlandı.")

    def seed_facility(self):
        print("\n[SEEDER] Tesis ve envanter verileri yükleniyor...")
        items = [
            ("1", "Olimpik Yüzme Havuzu", "Yüzme", "400"),
            ("1", "Tenis Kortu A", "Tenis", "250"),
            ("1", "Tenis Kortu B", "Tenis", "250"),
            ("1", "Kapalı Basketbol Sahası", "Basketbol", "300"),
            ("1", "Profesyonel Boks Ringi", "Boks", "150"),
            ("1", "Halı Saha (Açık)", "Futbol", "600"),
            ("2", "Koşu Bandı (Matrix)", None, None),
            ("2", "Eliptik Bisiklet", None, None),
            ("2", "Kürek Makinesi", None, None),
            ("2", "Serbest Ağırlık Seti", None, None),
            ("2", "Leg Press Makinesi", None, None)
        ]
        
        for item in items:
            t, name, sport, price = item
            if t == "1":
                self._facility_mgr.add_item(type=t, name=name, sport=sport, price=price)
            else:
                self._facility_mgr.add_item(type=t, name=name)
            self.generated_count += 1
        print("[SEEDER] Envanter veritabanı güncellendi.")

    def seed_finance(self, count=100):
        print(f"\n[SEEDER] {count} adet finansal işlem simüle ediliyor...")
        income_cats = [CAT_INCOME_DUES, CAT_INCOME_SALES, "Özel Ders", "Saha Kiralama", "Sponsorluk"]
        expense_cats = [CAT_EXPENSE_RENT, CAT_EXPENSE_SALARY, "Elektrik", "Su", "Temizlik", "Vergi", "Bakım"]
        
        for i in range(count):
            if random.random() > 0.4: # %60 Gelir
                t_type = "GELİR"
                cat = random.choice(income_cats)
                amt = str(random.randint(200, 5000))
            else: # %40 Gider
                t_type = "GİDER"
                cat = random.choice(expense_cats)
                amt = str(random.randint(500, 10000))
                
            desc = f"Simülasyon İşlemi #{i+1000}"
            
            self._finance_mgr.add_item(
                type=t_type, category=cat, amount=amt, description=desc
            )
            self.generated_count += 1
        print("[SEEDER] Muhasebe kayıtları oluşturuldu.")

    def run(self):
        print("="*60)
        print(f"SKYS OTOMATİK VERİ ÜRETİCİSİ - {self.get_seeder_version()}")
        print("="*60)
        
        start_time = time.time()
        
        self.seed_members(30)
        self.seed_staff(10)
        self.seed_facility()
        self.seed_finance(50)
        
        end_time = time.time()
        duration = end_time - start_time
        
        print("\n" + "="*60)
        print(f"İŞLEM TAMAMLANDI.")
        print(f"Toplam Üretilen Kayıt: {self.generated_count}")
        print(f"Geçen Süre: {duration:.2f} saniye")
        print("="*60)

if __name__ == "__main__":
    seeder = DataSeeder()
    seeder.run()