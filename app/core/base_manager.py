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
        return self._REPORT_DIR

    @classmethod
    def get_module_name(cls):
        return cls.__name__

    @classmethod
    def get_version(cls):
        return "1.0.0"

    @staticmethod
    def generate_unique_id():
        unique_id = str(uuid.uuid4())
        return unique_id[:8]

    @staticmethod
    def get_current_timestamp_str():
