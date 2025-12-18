import sys
import os
import time

# Modül yollarını ekle
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

from app.modules.member_module.member_manager import MemberManager
from app.modules.hr_module.hr_manager import HRManager
from app.modules.facility_module.facility_manager import FacilityManager
from app.modules.finance_module.finance_manager import FinanceManager
from app.core.backup_service import BackupService
from app.core.notification_service import NotificationService
from app.core.auth_manager import AuthManager
from app.core.dashboard_manager import DashboardManager
from app.core.ui_manager import ui
from app.core.constants import (
    APP_NAME, APP_VERSION, MENU_MAIN_TITLE, MENU_MEMBER_TITLE, 
    MENU_HR_TITLE, MENU_FACILITY_TITLE, MENU_FINANCE_TITLE, 
    MENU_SYSTEM_TITLE, ROLE_ADMIN, ROLE_USER, MSG_SUCCESS_LOGOUT
)

# Ana uygulama sınıfı
class MainApp:
    
    CONFIG = {
        "debug_mode": True,
        "language": "TR",
        "max_retries": 3
    }

    def __init__(self):
        ui.clear_screen()
        ui.show_loading_bar("Sistem Bileşenleri Yükleniyor", 1.5)
        
        print("[SİSTEM] Modüller yükleniyor...")
        self._auth_manager = AuthManager()
        
        # Giriş kontrolü
        if not self._auth_manager.login():
            print("Giriş başarısız. Sistem kapatılıyor.")
            sys.exit()

        # Modülleri yükle
        ui.show_loading_bar("Veritabanı Bağlantıları Kuruluyor", 1.0)
        self._member_manager = MemberManager()
        self._hr_manager = HRManager()
        self._facility_manager = FacilityManager()
        self._finance_manager = FinanceManager()
        self._backup_service = BackupService()
        self._notification_service = NotificationService()
        self._dashboard_manager = DashboardManager()
        
        ui.print_success("Tüm modüller hazır ve operasyonel.")
        time.sleep(1)

    # --- ENCAPSULATION ---
    
    @property
    def member_manager(self): return self._member_manager
    @property
    def hr_manager(self): return self._hr_manager
    @property
    def facility_manager(self): return self._facility_manager
    @property
    def finance_manager(self): return self._finance_manager

    # --- STATİC VE CLASS METOTLAR ---

    @staticmethod
    def get_app_info():
        return APP_NAME

    @classmethod
    def get_default_config(cls):
        return cls.CONFIG

    # --- MENÜLER ---

    def print_main_menu(self):
        user = self._auth_manager.current_user['username']
        role = self._auth_manager.current_user['role']
        
        ui.print_header(MENU_MAIN_TITLE, f"Kullanıcı: {user} | Rol: {role}")
        
        ui.print_menu_item("1", "Üye İşlemleri (Kayıt, Rapor)")
        ui.print_menu_item("2", "Personel İşlemleri (İK)")
        ui.print_menu_item("3", "Tesis ve Rezervasyon")
        ui.print_menu_item("4", "Finans ve Muhasebe")
        ui.print_menu_item("5", "Sistem Yönetimi & Yedekleme")
        ui.print_menu_item("6", "Hesap Ayarları (Şifre/Kullanıcı)")
        ui.print_menu_item("7", "Yönetici Paneli (Dashboard & Grafikler)")
        print("-" * 40)
        ui.print_menu_item("0", "Güvenli Çıkış")
        print()

    def handle_member_operations(self):
        # Üye işlemleri menüsü
        while True:
            ui.print_header(MENU_MEMBER_TITLE)
            ui.print_menu_item("1", "Yeni Üye Ekle")
            ui.print_menu_item("2", "Üyeleri Listele (Tablo)")
            ui.print_menu_item("3", "Üye Sil")
            ui.print_menu_item("4", "Üye Güncelle")
            ui.print_menu_item("5", "Sağlık Raporu")
            ui.print_menu_item("6", "Antrenman Programı")
            ui.print_menu_item("7", "HTML Raporu İndir")
            ui.print_menu_item("9", "Geri Dön")
            
            choice = ui.input_box("Seçiminiz")

            if choice == '1':
                print("\n[YENİ ÜYE KAYDI]")
                try:
                    name = ui.input_box("Ad")
                    surname = ui.input_box("Soyad")
                    phone = ui.input_box("Telefon")
                    email = ui.input_box("E-posta")
                    byear = ui.input_box("Doğum Yılı")
                    weight = ui.input_box("Kilo (kg)")
                    height = ui.input_box("Boy (cm)")
                    mtype = ui.input_box("Üyelik Tipi")

                    self.member_manager.add_item(
                        name=name, surname=surname, phone=phone, email=email,
                        birth_year=byear, weight=weight, height=height, membership_type=mtype
                    )
                except Exception as e:
                    ui.print_error(f"{e}")

            elif choice == '2':
                # Tablo Görünümü
                members = self.member_manager.members
                headers = ["ID", "Ad Soyad", "Tip", "Telefon", "Kilo"]
                rows = [[m.member_id, m.get_full_name(), m.membership_type, m.phone, m.weight] for m in members]
                ui.print_table(headers, rows)
                input("\nDevam etmek için Enter'a basın...")
            
            elif choice == '3':
                m_id = ui.input_box("Silinecek ID")
                self.member_manager.remove_item(m_id)

            elif choice == '4':
                m_id = ui.input_box("Güncellenecek ID")
                print("Boş bırakılan alanlar değişmez.")
                name = input("Yeni Ad: ")
                surname = input("Yeni Soyad: ")
                phone = input("Yeni Telefon: ")
                weight = input("Yeni Kilo: ")
                
                update_data = {}
                if name: update_data["name"] = name
                if surname: update_data["surname"] = surname
                if phone: update_data["phone"] = phone
                if weight: update_data["weight"] = weight
                
                if update_data:
                    self.member_manager.update_item(m_id, **update_data)

            elif choice == '5':
                m_id = ui.input_box("Raporlanacak ID")
                self.member_manager.generate_health_report(m_id)
                input("Devam...")

            elif choice == '6':
                m_id = ui.input_box("Program ID")
                self.member_manager.create_workout_program(m_id)
                input("Devam...")

            elif choice == '7':
                data = [m.to_dict() for m in self.member_manager.members]
                self.member_manager.export_to_html(data, "Uye_Listesi")

            elif choice == '9':
                break

    def handle_hr_operations(self):
        while True:
            ui.print_header(MENU_HR_TITLE)
            ui.print_menu_item("1", "Personel İşe Al")
            ui.print_menu_item("2", "Personel Listesi")
            ui.print_menu_item("3", "Personel Çıkar")
            ui.print_menu_item("4", "Maaş Bordrosu")
            ui.print_menu_item("5", "HTML Raporu")
            ui.print_menu_item("9", "Geri Dön")
            
            choice = ui.input_box("Seçim")
            
            if choice == '1':
                print("1: Antrenör | 2: Ofis")
                p_type = ui.input_box("Tip")
                name = ui.input_box("Ad")
                surname = ui.input_box("Soyad")
                phone = ui.input_box("Tel")
                salary = ui.input_box("Maaş")
                self.hr_manager.add_item(name=name, surname=surname, phone=phone, salary=salary, type=p_type)
            
            elif choice == '2':
                staff = self.hr_manager.staff_list
                headers = ["ID", "Ad Soyad", "Rol", "Maaş"]
                rows = [[s.staff_id, s.full_name, s.role, s.base_salary] for s in staff]
                ui.print_table(headers, rows)
                input("Devam...")
            
            elif choice == '3':
                p_id = ui.input_box("Silinecek ID")
                self.hr_manager.remove_item(p_id)
            
            elif choice == '4':
                self.hr_manager.payroll_report()
                input("Devam...")

            elif choice == '5':
                data = [s.to_dict() for s in self.hr_manager.staff_list]
                self.hr_manager.export_to_html(data, "Personel_Listesi")

            elif choice == '9':
                break

    def handle_facility_operations(self):
        while True:
            ui.print_header(MENU_FACILITY_TITLE)
            ui.print_menu_item("1", "Saha/Ekipman Ekle")
            ui.print_menu_item("2", "Envanter Listesi")
            ui.print_menu_item("3", "Rezervasyon Yap")
            ui.print_menu_item("4", "Bakım Raporu")
            ui.print_menu_item("5", "Durum Değiştir")
            ui.print_menu_item("9", "Geri Dön")
            
            choice = ui.input_box("Seçim")
            
            if choice == '1':
                t = ui.input_box("Tip (1:Saha, 2:Ekipman)")
                name = ui.input_box("Ad")
                if t == '1':
                    sport = ui.input_box("Spor")
                    price = ui.input_box("Fiyat")
                    self.facility_manager.add_item(type=t, name=name, sport=sport, price=price)
                elif t == '2':
                    self.facility_manager.add_item(type=t, name=name)

            elif choice == '2':
                # Tablo
                res = self.facility_manager.resources
                headers = ["ID", "Ad", "Durum"]
                rows = [[r.resource_id, r.name, r.status] for r in res]
                ui.print_table(headers, rows)
                input("Devam...")

            elif choice == '3':
                c_id = ui.input_box("Saha ID")
                date = ui.input_box("Tarih")
                hour = ui.input_box("Saat")
                m_name = ui.input_box("Üye Adı")
                self.facility_manager.make_reservation(c_id, date, hour, m_name)

            elif choice == '4':
                self.facility_manager.show_maintenance_report()
                input("Devam...")
                
            elif choice == '5':
                item_id = ui.input_box("ID")
                status = ui.input_box("Yeni Durum")
                self.facility_manager.update_item(item_id, status=status)

            elif choice == '9':
                break

    def handle_finance_operations(self):
        while True:
            ui.print_header(MENU_FINANCE_TITLE)
            ui.print_menu_item("1", "Gelir Ekle")
            ui.print_menu_item("2", "Gider Ekle")
            ui.print_menu_item("3", "İşlemleri Listele")
            ui.print_menu_item("4", "Bilanço Raporu")
            ui.print_menu_item("5", "İşlem Sil")
            ui.print_menu_item("6", "HTML Rapor")
            ui.print_menu_item("9", "Geri Dön")
            
            choice = ui.input_box("Seçim")
            
            if choice == '1':
                cat = ui.input_box("Kategori")
                amt = ui.input_box("Tutar")
                desc = ui.input_box("Açıklama")
                self.finance_manager.add_item(type="GELİR", category=cat, amount=amt, description=desc)
            
            elif choice == '2':
                cat = ui.input_box("Kategori")
                amt = ui.input_box("Tutar")
                desc = ui.input_box("Açıklama")
                self.finance_manager.add_item(type="GİDER", category=cat, amount=amt, description=desc)

            elif choice == '3':
                trans = self.finance_manager.transactions
                headers = ["Tarih", "Tip", "Kategori", "Tutar"]
                rows = [[t.date, t.t_type, t.category, t.amount] for t in trans]
                ui.print_table(headers, rows)
                input("Devam...")
            
            elif choice == '4':
                self.finance_manager.generate_general_report()
                input("Devam...")
            
            elif choice == '5':
                t_id = ui.input_box("Silinecek ID")
                self.finance_manager.remove_item(t_id)

            elif choice == '6':
                data = [t.to_dict() for t in self.finance_manager.transactions]
                self.finance_manager.export_to_html(data, "Finans_Dokumu")

            elif choice == '9':
                break

    def handle_system_operations(self):
        while True:
            ui.print_header(MENU_SYSTEM_TITLE)
            ui.print_menu_item("1", "Yedek Al")
            ui.print_menu_item("2", "Yedek Geri Yükle")
            ui.print_menu_item("3", "Hoşgeldin Mesajı Gönder")
            ui.print_menu_item("4", "Logları İzle")
            ui.print_menu_item("9", "Geri Dön")
            
            choice = ui.input_box("Seçim")
            
            if choice == '1':
                self._backup_service.create_backup()
                input("Devam...")
            
            elif choice == '2':
                backups = self._backup_service.list_backups()
                if backups:
                    sel = ui.input_box("Yedek İsmi")
                    if sel:
                        self._backup_service.restore_backup(sel)
                input("Devam...")
            
            elif choice == '3':
                members = self.member_manager.members
                print(f"Toplam {len(members)} üyeye mesaj gidecek.")
                if input("Onay (E/H)? ").upper() == 'E':
                    for m in members:
                        self._notification_service.send_notification(
                            m.get_full_name(), m.email, "WELCOME", type=m.membership_type
                        )
                input("Devam...")
            
            elif choice == '4':
                from app.core.logger import system_logger
                system_logger.read_logs()
                input("Devam...")

            elif choice == '9':
                break

    def handle_account_settings(self):
        while True:
            ui.print_header("HESAP AYARLARI")
            ui.print_menu_item("1", "Şifre Değiştir")
            ui.print_menu_item("2", "Yeni Kullanıcı Oluştur (Admin)")
            ui.print_menu_item("9", "Geri Dön")
            
            choice = ui.input_box("Seçim")
            
            if choice == '1':
                self._auth_manager.change_password()
                input("Devam...")
            elif choice == '2':
                user = ui.input_box("Yeni Kullanıcı Adı")
                pwd = ui.input_box("Yeni Şifre")
                role = ui.input_box(f"Rol ({ROLE_ADMIN}/{ROLE_USER})")
                self._auth_manager.register_user("admin", user, pwd, role)
                input("Devam...")
            elif choice == '9':
                break

    def run(self):
        while True:
            self.print_main_menu()
            choice = ui.input_box("Seçiminiz")

            if choice == '1':
                self.handle_member_operations()
            elif choice == '2':
                self.handle_hr_operations()
            elif choice == '3':
                self.handle_facility_operations()
            elif choice == '4':
                self.handle_finance_operations()
            elif choice == '5':
                self.handle_system_operations()
            elif choice == '6':
                self.handle_account_settings()
            elif choice == '7':
                self._dashboard_manager.show_main_dashboard()
            elif choice == '0':
                self._auth_manager.logout()
                ui.show_loading_bar(MSG_SUCCESS_LOGOUT, 1.0)
                break
            else:
                ui.print_error("Geçersiz seçim!")
                time.sleep(0.5)

if __name__ == "__main__":
    app = MainApp()
    app.run()