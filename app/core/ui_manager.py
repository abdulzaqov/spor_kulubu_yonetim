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
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    
    # Çerçeve Karakterleri
    BORDER_H = UI_BORDER_H
    BORDER_V = UI_BORDER_V
    CORNER_TL = UI_CORNER_TL
    CORNER_TR = UI_CORNER_TR
    CORNER_BL = UI_CORNER_BL
    CORNER_BR = UI_CORNER_BR

    def __init__(self):
        # Encapsulation için gizli değişken
        self._current_theme = "DARK"
        self._refresh_rate = 0.1

    # --- ENCAPSULATION (Madde h) ---
    
    @property
    def current_theme(self):
        return self._current_theme

    @current_theme.setter
    def current_theme(self, value):
        if value in ["DARK", "LIGHT"]:
            self._current_theme = value
        else:
            print("Geçersiz tema.")

    @property
    def refresh_rate(self):
        return self._refresh_rate
    
    @refresh_rate.setter
    def refresh_rate(self, value):
        if 0.01 <= float(value) <= 1.0:
            self._refresh_rate = float(value)

    # --- STATIC VE CLASS METOTLAR ---

    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    @classmethod
    def get_theme_colors(cls):
        return ["BLUE", "GREEN", "RED", "YELLOW"]

    # --- UI BİLEŞENLERİ ---

    def print_header(self, title, subtitle=""):
        self.clear_screen()
        width = 60
        print(f"{self.OKCYAN}{self.CORNER_TL}" + self.BORDER_H * width + f"{self.CORNER_TR}")
        print(f"{self.BORDER_V}{' ' * width}{self.BORDER_V}")
        
        title_padding = (width - len(title)) // 2
        print(f"{self.BORDER_V}{' ' * title_padding}{self.BOLD}{title}{self.ENDC}{self.OKCYAN}{' ' * (width - title_padding - len(title))}{self.BORDER_V}")
        
        if subtitle:
            sub_padding = (width - len(subtitle)) // 2
            print(f"{self.BORDER_V}{' ' * sub_padding}{subtitle}{' ' * (width - sub_padding - len(subtitle))}{self.BORDER_V}")
            
        print(f"{self.BORDER_V}{' ' * width}{self.BORDER_V}")
        print(f"{self.CORNER_BL}" + self.BORDER_H * width + f"{self.CORNER_BR}{self.ENDC}")
        print()

    def show_loading_bar(self, task_name, duration=1.0):
        print(f"{task_name}...")
        width = 40
        steps = 20
        # Property kullanımı
        delay = duration / steps
        
        for i in range(steps + 1):
            percent = int((i / steps) * 100)
            filled = int((i / steps) * width)
            bar = "█" * filled + "-" * (width - filled)
            
            color = self.OKGREEN if i == steps else self.OKBLUE
            sys.stdout.write(f"\r{color}[{bar}] {percent}%{self.ENDC}")
            sys.stdout.flush()
            time.sleep(delay)
        print("\n")

    def print_menu_item(self, key, description):
        print(f"  {self.BOLD}[{key}]{self.ENDC} {description}")

    def print_table(self, headers, rows):
        if not rows:
            print(f"{self.WARNING}[TABLO] Gösterilecek veri yok.{self.ENDC}")
            return

        col_widths = [len(str(h)) for h in headers]
        for row in rows:
            for i, val in enumerate(row):
                if len(str(val)) > col_widths[i]:
                    col_widths[i] = len(str(val))
        
        col_widths = [w + 2 for w in col_widths]
        separator = "+" + "+".join(["-" * w for w in col_widths]) + "+"
        
        print(separator)
        header_row = "|"
        for i, h in enumerate(headers):
            header_row += f" {str(h).upper():<{col_widths[i]-1}}|"
        print(header_row)
        print(separator)
        
        for row in rows:
            row_str = "|"
            for i, val in enumerate(row):
                row_str += f" {str(val):<{col_widths[i]-1}}|"
            print(row_str)
        print(separator)

    def print_success(self, message):
        print(f"\n{self.OKGREEN}[BAŞARILI] {message}{self.ENDC}")

    def print_error(self, message):
        print(f"\n{self.FAIL}[HATA] {message}{self.ENDC}")

    def print_warning(self, message):
        print(f"\n{self.WARNING}[UYARI] {message}{self.ENDC}")

    def input_box(self, prompt_text):
        return input(f"{self.OKBLUE}{prompt_text}: {self.ENDC}")

ui = UIManager()