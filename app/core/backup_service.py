import os
import shutil
import datetime
import time
from app.core.logger import system_logger
from app.core.constants import BACKUP_DIR, MSG_SUCCESS_BACKUP, MSG_SUCCESS_RESTORE

# Sistem verilerini güvenli bir şekilde yedekleyen ve geri yükleyen servis sınıfı.
# Bu sınıf, veri kaybını önlemek için kritik öneme sahiptir.
class BackupService:
    
    # Yedekleme ayarları (Encapsulated)
    _BACKUP_DIR = BACKUP_DIR
    _DATA_DIR = "data"
    _MAX_BACKUPS = 5

    def __init__(self):
        self._initialize_backup_dir()

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def get_timestamp():
        return datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    @classmethod
    def get_backup_limit(cls):
        return cls._MAX_BACKUPS

    # --- ENCAPSULATION ---

    @property
    def backup_dir(self):
        return self._BACKUP_DIR

    @property
    def data_dir(self):
        return self._DATA_DIR

    # --- İŞLEVSEL METOTLAR ---

    def _initialize_backup_dir(self):
        """Yedekleme klasörünü hazırlar."""
        if not os.path.exists(self.backup_dir):
            try:
                os.makedirs(self.backup_dir)
                system_logger.log_info(f"Backup klasörü oluşturuldu: {self.backup_dir}", "BACKUP")
            except Exception as e:
                system_logger.log_error(f"Backup klasör hatası: {e}", "BACKUP")

    def create_backup(self):
        """Mevcut verileri yedekler."""
        print("\n[BACKUP] Yedekleme işlemi başlatılıyor...")
        
        # Data klasörü var mı kontrol et
        if not os.path.exists(self.data_dir):
            print("[HATA] Yedeklenecek veri klasörü bulunamadı.")
            return False

        timestamp = self.get_timestamp()
        backup_name = f"backup_{timestamp}"
        backup_path = os.path.join(self.backup_dir, backup_name)

        try:
            # Klasörü kopyala
            shutil.copytree(self.data_dir, backup_path)
            
            print(f"[BAŞARILI] {MSG_SUCCESS_BACKUP}: {backup_name}")
            system_logger.log_info(f"Yedek alındı: {backup_name}", "BACKUP")
            
            # Eski yedekleri temizle
            self._cleanup_old_backups()
            return True
            
        except Exception as e:
            err_msg = f"Yedekleme sırasında hata: {e}"
            print(f"[HATA] {err_msg}")
            system_logger.log_error(err_msg, "BACKUP")
            return False

    def list_backups(self):
        """Mevcut yedekleri listeler."""
        if not os.path.exists(self.backup_dir):
            print("Henüz hiç yedek alınmamış.")
            return []

        backups = sorted(os.listdir(self.backup_dir), reverse=True)
        print("\n--- MEVCUT YEDEKLER ---")
        for i, bk in enumerate(backups):
            print(f"{i+1}. {bk}")
        print("-" * 30)
        return backups

    def restore_backup(self, backup_name):
        """Belirtilen yedeği geri yükler."""
        source_path = os.path.join(self.backup_dir, backup_name)
        
        if not os.path.exists(source_path):
            print("[HATA] Yedek dosyası bulunamadı.")
            return False

        print(f"\n[UYARI] '{backup_name}' yedeği geri yüklenecek.")
        print("Mevcut veriler silinecektir! Emin misiniz?")
        confirm = input("Onay (EVET yazın): ")
        
        if confirm != "EVET":
            print("İşlem iptal edildi.")
            return False

        try:
            # Mevcut veriyi sil
            if os.path.exists(self.data_dir):
                shutil.rmtree(self.data_dir)
            
            # Yedeği kopyala
            shutil.copytree(source_path, self.data_dir)
            
            print(f"[BAŞARILI] {MSG_SUCCESS_RESTORE}")
            system_logger.log_warning(f"Sistem geri yüklendi: {backup_name}", "BACKUP")
            return True
            
        except Exception as e:
            print(f"[KRİTİK HATA] Geri yükleme başarısız: {e}")
            system_logger.log_error(f"Restore hatası: {e}", "BACKUP")
            return False

    def _cleanup_old_backups(self):
        """Eski yedekleri siler (Limit aşımında)."""
        backups = sorted(os.listdir(self.backup_dir), key=lambda x: os.path.getctime(os.path.join(self.backup_dir, x)))
        
        while len(backups) > self.get_backup_limit():
            to_delete = backups.pop(0) # En eskiyi al
            full_path = os.path.join(self.backup_dir, to_delete)
            try:
                shutil.rmtree(full_path)
                print(f"[SİSTEM] Eski yedek silindi: {to_delete}")
                system_logger.log_info(f"Otomatik temizlik: {to_delete}", "BACKUP")
            except Exception as e:
                print(f"Silme hatası: {e}")

# Test bloğu
if __name__ == "__main__":
    bs = BackupService()
    bs.create_backup()
    bs.list_backups()