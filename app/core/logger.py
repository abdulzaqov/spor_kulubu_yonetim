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
        filepath = os.path.join(self.log_dir, filename) # Property kullanımı
        
        timestamp = self.get_timestamp()
        formatted_message = f"[{timestamp}] [{level:<8}] [{module:<10}] {message}\n"
        
        try:
            with open(filepath, "a", encoding="utf-8") as f:
                f.write(formatted_message)
        except Exception as e:
            print(f"[LOGGER HATASI] Dosyaya yazılamadı: {e}")

    def log_info(self, message, module="GENERAL"):
        self._write_to_file(self.LEVEL_INFO, message, module)

    def log_warning(self, message, module="GENERAL"):
        print(f"[UYARI] {message}")
        self._write_to_file(self.LEVEL_WARNING, message, module)

    def log_error(self, message, module="GENERAL"):
        self._write_to_file(self.LEVEL_ERROR, message, module)

    def log_transaction(self, user, action, amount, currency="TL"):
        msg = f"İŞLEM: {user} -> {action} -> {amount} {currency}"
        self._write_to_file("FINANCE", msg, module="FINANCE")
        
    def read_logs(self, limit=10):
        filename = self.get_log_filename()
        filepath = os.path.join(self.log_dir, filename)
        
        if not os.path.exists(filepath):
            print("Bugüne ait log kaydı bulunamadı.")
            return

        print(f"\n--- SON {limit} LOG KAYDI ---")
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                lines = f.readlines()
                last_lines = lines[-limit:]
                for line in last_lines:
                    print(line.strip())
        except Exception:
            print("Log okuma hatası.")
        print("-" * 30)

system_logger = Logger()