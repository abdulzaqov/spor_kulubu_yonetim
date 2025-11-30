from abc import ABC, abstractmethod
import uuid
from datetime import datetime
import os
from app.core.logger import system_logger
from app.core.constants import REPORT_DIR, DATETIME_FMT

# Tüm manager'lar için base sınıf
class BaseManager(ABC):
    _REPORT_DIR = REPORT_DIR

    def __init__(self):
        system_logger.log_info(f"{self.get_module_name()} başlatıldı.", self.get_module_name())

    # --- ENCAPSULATION (Madde h) ---
    @property
    def report_dir(self):
