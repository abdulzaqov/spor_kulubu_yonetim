from app.core.base_manager import BaseManager
from app.core.data_manager import DataManager
from app.modules.hr_module.staff import Trainer, OfficeStaff, create_staff_from_dict
from app.core.constants import FILE_STAFF

# İnsan Kaynakları süreçlerini yöneten sınıf.
class HRManager(BaseManager):
    
    DATA_FILE = FILE_STAFF
    MAX_STAFF_COUNT = 50

    def __init__(self):
        # Encapsulation için gizli değişken (_ ile başlar)
        self._staff_list = self._load_staff()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def is_salary_valid(salary):
        try:
            return float(salary) >= 17002
        except:
            return False

    @classmethod
    def get_max_staff_limit(cls):
        return cls.MAX_STAFF_COUNT

    # --- ENCAPSULATION (Madde h) ---
    
    @property
    def staff_list(self):
        return self._staff_list

    @staff_list.setter
    def staff_list(self, value):
        if isinstance(value, list):
            self._staff_list = value
        else:
            print("[HATA] Personel listesi geçersiz format.")

    def _load_staff(self):
        raw_data = DataManager.load_data(self.DATA_FILE)
        loaded_list = []
        for item in raw_data:
            try:
                obj = create_staff_from_dict(item)
                loaded_list.append(obj)
            except Exception as e:
                print(f"[İK HATA] Personel yükleme hatası: {e}")
        return loaded_list

    def _save_staff(self):
        # Property üzerinden erişim
        data = [s.to_dict() for s in self.staff_list]
        DataManager.save_data(self.DATA_FILE, data)

    # --- SOYUT METOTLAR ---

    def add_item(self, **kwargs):
        """
        Sisteme yeni bir personel kaydı ekler (İşe Alım Süreci).

        Bu metot, insan kaynakları prosedürlerine uygun olarak yeni bir personel
        kartı oluşturur. İşlem sırasında şu adımlar izlenir:
        1. Mevcut personel kotasının dolu olup olmadığı kontrol edilir.
        2. Gelen ad, soyad ve maaş bilgilerinin doğruluğu (Validasyon) denetlenir.
        3. Maaşın yasal asgari ücretin altında olup olmadığına bakılır.
        4. Personel tipine göre (Antrenör veya Ofis) uygun nesne factory ile üretilir.
        5. Veri kalıcı olarak JSON dosyasına işlenir.

        Args:
            **kwargs: Personel bilgilerini içeren parametreler.
                - name (str): Personelin adı.
                - surname (str): Personelin soyadı.
                - phone (str): İletişim numarası.
                - salary (str/float): Brüt taban maaş.
                - type (str): Personel tipi ('1' Antrenör, '2' Ofis).

        Raises:
            ValueError: Maaş negatifse veya isim bilgileri eksikse.
            Exception: Dosya yazma hatası oluşursa.
        """
        
        print("\n--- İŞE ALIM SÜRECİ ---")
        
        if len(self.staff_list) >= self.get_max_staff_limit():
            self.show_error_message("Maksimum personel kapasitesine ulaşıldı.")
            return

        name = kwargs.get("name")
        surname = kwargs.get("surname")
        phone = kwargs.get("phone")
        salary = kwargs.get("salary")
        role_type = kwargs.get("type")

        if not name or not surname:
            self.show_error_message("Ad ve Soyad zorunludur.")
            return

        if not self.is_salary_valid(salary):
            self.show_error_message("Maaş asgari ücretin (17002 TL) altında olamaz!")
            return

        new_id = BaseManager.generate_unique_id()

        try:
            if role_type == "1":
                new_staff = Trainer(new_id, name, surname, phone, salary)
            elif role_type == "2":
                new_staff = OfficeStaff(new_id, name, surname, phone, salary)
            else:
                self.show_error_message("Geçersiz personel tipi seçildi.")
                return

            # Property üzerinden listeye ekleme
            self.staff_list.append(new_staff)
            self._save_staff()
            self.show_success_message(f"Tebrikler! {new_staff.full_name} kadroya dahil edildi.")

        except ValueError as e:
            self.show_error_message(f"Kayıt Hatası: {e}")

    def remove_item(self, item_id):
        target = None
        for s in self.staff_list:
            if s.staff_id == item_id:
                target = s
                break
        
        if target:
            self.staff_list.remove(target)
            self._save_staff()
            self.show_success_message(f"{target.full_name} ile yollar ayrıldı.")
        else:
            self.show_error_message("Personel bulunamadı.")

    def list_items(self):
        print(f"\n{'ID':<10} {'AD SOYAD':<25} {'GÖREV':<15} {'MAAŞ (BRÜT)':<15}")
        print("-" * 70)
        for s in self.staff_list:
            print(f"{s.staff_id:<10} {s.full_name:<25} {s.role:<15} {s._base_salary:<15}")
        print("-" * 70)
        print(f"Toplam Personel: {len(self.staff_list)}")

    def update_item(self, item_id, **kwargs):
        pass

    def payroll_report(self):
        """
        Tüm personelin aylık maaş bordrosunu hesaplar ve raporlar.

        Bu metot, 'Polymorphism' (Çok Biçimlilik) ilkesinin en net görüldüğü yerdir.
        Listedeki her bir personel nesnesi (Trainer veya OfficeStaff) için,
        o sınıfın kendine ait 'calculate_total_salary()' metodu çağrılır.
        
        - Antrenörler için: Taban Maaş + (Ders Sayısı * Ders Ücreti) - Vergi
        - Ofis Personeli için: Taban Maaş + (Mesai Saati * Mesai Ücreti) - Vergi
        
        Sonuçlar konsola detaylı bir tablo olarak basılır ve toplam şirket maliyeti hesaplanır.

        Returns:
            None: Çıktı direkt konsola verilir.
        """
        
        print("\n" + "$"*40)
        print("        AYLIK MAAŞ BORDROSU")
        print("$"*40)
        
        total_payout = 0
        
        for s in self.staff_list:
            net_salary = s.calculate_total_salary()
            total_payout += net_salary
            
            print(f"Personel: {s.full_name:<20} | Rol: {s.role}")
            print(f" -> Brüt Maaş: {s._base_salary:.2f}")
            print(f" -> Net Ödenecek: {net_salary:.2f} TL")
            print("-" * 30)
        
        print(f"TOPLAM ŞİRKET MALİYETİ: {total_payout:.2f} TL")
        print("$"*40 + "\n")