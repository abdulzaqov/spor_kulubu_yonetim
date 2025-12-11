import os
import datetime
from app.core.constants import LOG_DIR, DATETIME_FMT

# Sistemdeki tüm olayları kayıt altına alan Loglama Servisi.
class Logger:
    
    # Encapsulation için gizli değişken
    _LOG_DIR = LOG_DIR
    
    LEVEL_INFO = "INFO"
    LEVEL_WARNING = "WARNING"
    LEVEL_ERROR = "ERROR"
    LEVEL_CRITICAL = "CRITICAL"

    def __init__(self):
        # Property üzerinden erişim
        if not os.path.exists(self.log_dir):
            try:
                os.makedirs(self.log_dir)
                print(f"[LOGGER] Log klasörü oluşturuldu: {self.log_dir}")
            except OSError as e:
                print(f"[LOGGER] Klasör oluşturma hatası: {e}")

    # --- ENCAPSULATION (Madde h) ---
    @property
    def log_dir(self):
        return self._LOG_DIR

    @log_dir.setter
    def log_dir(self, value):
        # Log klasörü çalışma anında değiştirilemez kuralı
        print("[LOGGER] Uyarı: Log dizini değiştirilemez.")

    @staticmethod
    def get_timestamp():
        return datetime.datetime.now().strftime(DATETIME_FMT + ".%f")[:-3]

    @classmethod
    def get_log_filename(cls):
        date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        return f"log_{date_str}.txt"

    def _write_to_file(self, level, message, module="SYSTEM"):
        filename = self.get_log_filename()
