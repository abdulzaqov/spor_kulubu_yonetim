from app.core.base_manager import BaseManager
from app.core.data_manager import DataManager
from app.modules.facility_module.inventory import SportsCourt, Equipment, create_resource_from_dict
from app.core.constants import (
    FILE_INVENTORY, DATE_FMT, MSG_SUCCESS_ADD, MSG_SUCCESS_DELETE, MSG_SUCCESS_UPDATE,
    ERR_FACILITY_DATE_FORMAT, ERR_FACILITY_CLOSED, ERR_FACILITY_MAINTENANCE, ERR_FACILITY_CONFLICT,
    MSG_ERR_NOT_FOUND, REPORT_HEADER_FACILITY
)
import datetime

# Tesis, envanter ve rezervasyon süreçlerini yöneten sınıf.
class FacilityManager(BaseManager):
    
    DATA_FILE = FILE_INVENTORY
    MAX_RESERVATIONS_PER_DAY = 15

    def __init__(self):
        # Kapsülleme (_resources)
        self._resources = self._load_resources()

    # --- STATIC VE CLASS METOTLAR (Madde e) ---

    @staticmethod
    def validate_date_string(date_text):
        try:
            datetime.datetime.strptime(date_text, DATE_FMT)
            return True
        except ValueError:
            return False

    @classmethod
    def get_rules(cls):
        return "1. Ekipmanlara zarar vermeyin.\n2. Rezervasyon saatlerine uyun."

    # --- ENCAPSULATION (Madde h) ---

    @property
    def resources(self):
        return self._resources

    @resources.setter
    def resources(self, value):
        if isinstance(value, list):
            self._resources = value
        else:
            print("[HATA] Envanter listesi hatalı.")

    def _load_resources(self):
        raw_data = DataManager.load_data(self.DATA_FILE)
        res_list = []
        print("[TESİS] Veriler yükleniyor...")
        for item in raw_data:
            try:
                obj = create_resource_from_dict(item)
                res_list.append(obj)
            except Exception as e:
                print(f"[HATA] Envanter yükleme hatası: {e}")
        return res_list

    def _save_resources(self):
        data = [r.to_dict() for r in self.resources]
        if DataManager.save_data(self.DATA_FILE, data):
            print("[TESİS] Veriler güncellendi.")
        else:
            print("[HATA] Kayıt başarısız!")

    # --- SOYUT METOTLAR ---

    def add_item(self, **kwargs):
        r_type = kwargs.get("type") 
        name = kwargs.get("name")
        
        if not name or len(name) < 2:
            self.show_error_message("İsim çok kısa.")
            return

        new_id = BaseManager.generate_unique_id()

        try:
            if r_type == '1': 
                sport = kwargs.get("sport")
                price = kwargs.get("price")
                if not sport or not price:
                    raise ValueError("Saha için spor türü ve fiyat zorunlu.")
                new_item = SportsCourt(new_id, name, sport, price)
                
            elif r_type == '2': 
                date = datetime.datetime.now().strftime("%Y-%m-%d")
                new_item = Equipment(new_id, name, date)
            else:
                self.show_error_message("Geçersiz tip.")
                return

            self.resources.append(new_item)
            self._save_resources()
            self.show_success_message(f"{MSG_SUCCESS_ADD} {name} (ID: {new_id})")

        except ValueError as e:
            self.show_error_message(str(e))

    def remove_item(self, item_id):
        found = None
        for r in self.resources:
            if r.resource_id == item_id:
                found = r
                break
        
        if found:
            self.resources.remove(found)
            self._save_resources()
            self.show_success_message(f"{MSG_SUCCESS_DELETE} {found.name}")
        else:
            self.show_error_message(MSG_ERR_NOT_FOUND)

    def list_items(self):
        print(f"\n{'ID':<10} {'AD':<25} {'TÜR':<15} {'DURUM':<10}")
        print("-" * 65)
        for r in self.resources:
            r_type = "Saha" if isinstance(r, SportsCourt) else "Ekipman"
            status_symbol = "🟢" if r.status == "Aktif" else "🔴"
            print(f"{r.resource_id:<10} {r.name:<25} {r_type:<15} {status_symbol} {r.status}")
        print("-" * 65)

    def update_item(self, item_id, **kwargs):
        target = None
        for r in self.resources:
            if r.resource_id == item_id:
                target = r
                break
        
        if target:
            if "status" in kwargs:
                target.status = kwargs["status"]
                self._save_resources()
                self.show_success_message(MSG_SUCCESS_UPDATE)
        else:
            self.show_error_message(MSG_ERR_NOT_FOUND)

    def make_reservation(self, court_id, date, hour, member_name):
        """
        Belirtilen saha ve saat için yeni bir rezervasyon kaydı oluşturur.

        Bu metot, projenin en kritik iş mantıklarından (Business Logic) birini barındırır.
        Rezervasyon oluşturulmadan önce sırasıyla şu güvenlik kontrolleri yapılır:
        
        1. Tarih Formatı Kontrolü: Girilen tarihin 'YYYY-AA-GG' formatında olup olmadığı.
        2. Çalışma Saatleri Kontrolü: Tesisin açık olduğu saatler (09:00 - 22:00) arası mı?
        3. Saha Durum Kontrolü: Seçilen saha 'Bakımda' veya 'Arızalı' durumda mı?
        4. Çakışma Kontrolü (Conflict Check): Seçilen tarih ve saatte başka bir üyenin
           rezervasyonu var mı? (Bu adım çifte rezervasyonu önler).

        Eğer tüm kontrollerden geçerse rezervasyon onaylanır ve veritabanına işlenir.

        Args:
            court_id (str): Rezervasyon yapılacak sahanın benzersiz ID'si.
            date (str): Rezervasyon tarihi (YYYY-AA-GG).
            hour (str/int): Rezervasyon saati (Sadece tam saatler, örn: 14).
            member_name (str): Rezervasyonu yapan üyenin adı.

        Returns:
            None: Sonuç kullanıcıya mesaj olarak gösterilir.
        """
        
        print("\n--- REZERVASYON İŞLEMİ ---")
        
        if not self.validate_date_string(date):
            self.show_error_message(ERR_FACILITY_DATE_FORMAT)
            return

        if not SportsCourt.is_hour_valid(hour):
            self.show_error_message(ERR_FACILITY_CLOSED)
            return

        target_court = None
        for r in self.resources:
            if r.resource_id == court_id and isinstance(r, SportsCourt):
                target_court = r
                break
        
        if not target_court:
            self.show_error_message("Belirtilen ID ile bir spor sahası bulunamadı.")
            return

        if target_court.status != "Aktif":
            self.show_error_message(ERR_FACILITY_MAINTENANCE)
            return

        is_busy = False
        busy_user = ""
        for res in target_court.reservations:
            if res["date"] == date and str(res["hour"]) == str(hour):
                is_busy = True
                busy_user = res["member"]
                break
        
        if is_busy:
            self.show_error_message(f"{ERR_FACILITY_CONFLICT} (Rezervasyon Sahibi: {busy_user})")
        else:
            target_court.add_reservation(date, hour, member_name)
            self._save_resources()
            self.show_success_message(f"ONAYLANDI: {target_court.name} | {date} {hour}:00 | Üye: {member_name}")

    def show_maintenance_report(self):
        print("\n" + "="*40)
        print(REPORT_HEADER_FACILITY)
        print("="*40)
        
        critical_count = 0
        warning_count = 0
        
        for r in self.resources:
            if isinstance(r, Equipment):
                if r.status == "Arızalı":
                    print(f"[KRİTİK] {r.name} ({r.resource_id}) -> Cihaz ARIZALI işaretlenmiş!")
                    critical_count += 1
                elif r.needs_maintenance():
                    print(f"[UYARI]  {r.name} ({r.resource_id}) -> Bakım zamanı gelmiş/geçmiş.")
                    warning_count += 1
                    
        print("-" * 40)
        if critical_count == 0 and warning_count == 0:
            print("Mükemmel! Tesis genel durumu %100 operasyonel.")
        else:
            print(f"Özet: {critical_count} Kritik Arıza, {warning_count} Bakım Uyarısı.")
        print("="*40 + "\n")