import os
import sys
import time
from app.core.constants import (
    UI_BORDER_H, UI_BORDER_V, UI_CORNER_TL, UI_CORNER_TR, 
    UI_CORNER_BL, UI_CORNER_BR, UI_ICON_SUCCESS, UI_ICON_ERROR, UI_ICON_WARNING
)

# Kullanıcı arayüzü (CLI) işlemlerini yöneten sınıf.
# Menüler, tablolar, yükleme animasyonları ve renkli çıktılar sağlar.
class UIManager:
    
    # ANSI Renk Kodları
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
