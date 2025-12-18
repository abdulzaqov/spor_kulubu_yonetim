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
        now = datetime.now()
        return now.strftime(DATETIME_FMT)

    @staticmethod
    def validate_string_input(text, min_length=2):
        if not isinstance(text, str):
            return False
        if len(text.strip()) < min_length:
            return False
        return True

    @abstractmethod
    def add_item(self, **kwargs): pass

    @abstractmethod
    def remove_item(self, item_id): pass

    @abstractmethod
    def list_items(self): pass

    @abstractmethod
    def update_item(self, item_id, **kwargs): pass

    def export_to_html(self, data_list, filename_prefix):
        # HTML raporu oluştur
        if not data_list:
            self.show_error_message("Dışa aktarılacak veri yok.")
            return

        # Property kullanımı
        if not os.path.exists(self.report_dir):
            os.makedirs(self.report_dir)

        filename = f"{filename_prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(self.report_dir, filename)
        
        system_logger.log_info(f"HTML raporu oluşturuluyor: {filename}", self.get_module_name())

        try:
            html_content = f"""
            <html>
            <head>
                <title>{filename_prefix} Raporu</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 20px; }}
                    h1 {{ color: #2c3e50; }}
                    table {{ border-collapse: collapse; width: 100%; }}
                    th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                    th {{ background-color: #4CAF50; color: white; }}
                    tr:nth-child(even) {{ background-color: #f2f2f2; }}
                </style>
            </head>
            <body>
                <h1>{filename_prefix} Raporu</h1>
                <p>Oluşturulma Tarihi: {self.get_current_timestamp_str()}</p>
                <table>
            """
            
            if len(data_list) > 0:
                html_content += "<thead><tr>"
                headers = data_list[0].keys()
                for h in headers:
                    html_content += f"<th>{str(h).upper()}</th>"
                html_content += "</tr></thead>"

            html_content += "<tbody>"
            for item in data_list:
                html_content += "<tr>"
                for key, val in item.items():
                    html_content += f"<td>{val}</td>"
                html_content += "</tr>"
            html_content += "</tbody>"
            
            html_content += """
                </table>
                <p>Spor Kulübü Yönetim Sistemi/p>
            </body>
            </html>
            """
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(html_content)
                
            self.show_success_message(f"Rapor oluşturuldu: {filepath}")
            system_logger.log_info("HTML raporu başarıyla kaydedildi.", self.get_module_name())
            
        except Exception as e:
            err_msg = f"HTML oluşturma hatası: {e}"
            print(err_msg)
            system_logger.log_error(err_msg, self.get_module_name())
    
    def show_success_message(self, message):
        print("\n" + "="*40)
        print(f"BAŞARILI: {message}")
        print("="*40 + "\n")
        system_logger.log_info(f"İşlem Başarılı: {message}", self.get_module_name())

    def show_error_message(self, message):
        print("\n" + "!"*40)
        print(f"HATA: {message}")
        print("!"*40 + "\n")
        system_logger.log_error(f"Kullanıcı Hatası: {message}", self.get_module_name())