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
