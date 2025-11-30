import os
import datetime
from app.core.constants import LOG_DIR, DATETIME_FMT

# Sistemdeki tüm olayları kayıt altına alan Loglama Servisi.
class Logger:
    
    # Encapsulation için gizli değişken
    _LOG_DIR = LOG_DIR
    
    LEVEL_INFO = "INFO"
    LEVEL_WARNING = "WARNING"
